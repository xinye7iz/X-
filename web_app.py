# -*- coding: utf-8 -*-
"""
X(Twitter) 视频下载器 - Web界面
使用Flask创建网页版界面
"""

import os
import sys
import json
import threading
import io
import json
from flask import Flask, render_template, request, jsonify, Response
from pathlib import Path

# 导入全局下载进度状态
try:
    from x_video_downloader import download_progress
except ImportError:
    download_progress = {
        'progress': '0%',
        'speed': '',
        'eta': '',
        'status': 'idle'
    }

# 强制 UTF-8 输出（Windows 兼容）
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    # 安全 print 函数
    import builtins
    _original_print = builtins.print
    def print(*args, **kwargs):
        kwargs.setdefault('file', sys.stdout)
        _original_print(*args, **kwargs)

# 添加day 10目录到Python路径
sys.path.insert(0, str(Path(__file__).parent))

from x_video_downloader import XVideoDownloader

app = Flask(__name__)

# 存储下载状态
download_status = {
    'status': 'idle',  # idle, downloading, success, error
    'message': '',
    'progress': 0,
    'current_url': '',
    'download_count': 0,
    'success_count': 0,
    'fail_count': 0
}

# 下载器实例
downloader = None


def progress_callback(d):
    """下载进度回调"""
    global download_status
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', 'N/A')
        speed = d.get('_speed_str', 'N/A')
        eta = d.get('_eta_str', 'N/A')
        download_status['progress'] = percent
        download_status['message'] = f"下载进度: {percent} | 速度: {speed} | 剩余时间: {eta}"
    elif d['status'] == 'finished':
        download_status['message'] = "下载完成，正在处理..."


@app.route('/')
def index():
    """主页"""
    return render_template('index.html')


@app.route('/api/download', methods=['POST'])
def download_video():
    """下载视频API"""
    global download_status, downloader
    
    try:
        data = request.get_json()
        if data is None:
            return jsonify({
                'success': False,
                'message': '请求数据格式错误'
            }), 400
        
        url = data.get('url', '').strip()
        save_path = data.get('save_path', '').strip()
        
        if not url:
            return jsonify({
                'success': False,
                'message': '请输入有效的链接'
            }), 400
        
        # 检查是否为有效的X/Twitter链接
        if not ('x.com/' in url or 'twitter.com/' in url):
            return jsonify({
                'success': False,
                'message': '请输入有效的X/Twitter链接'
            }), 400
        
        # 初始化下载器（每次下载新建实例，支持自定义保存路径）
        
        # 重置状态
        download_status = {
            'status': 'downloading',
            'message': '开始下载...',
            'progress': 0,
            'current_url': url,
            'download_count': download_status.get('download_count', 0) + 1,
            'success_count': download_status.get('success_count', 0),
            'fail_count': download_status.get('fail_count', 0)
        }
        
        # 在后台线程中执行下载
        def run_download():
            global download_status
            try:
                # 使用web_mode=True避免打印特殊字符
                # 每次下载新建下载器实例，支持自定义保存路径
                output_dir = "x_videos"
                if save_path:
                    # 校验路径合法性（仅允许字母、数字、下划线、短横线、斜杠）
                    import re
                    if re.match(r'^[a-zA-Z0-9_\-\\/]+$', save_path):
                        output_dir = save_path
                    else:
                        download_status['message'] = '❌ 保存路径包含非法字符，请使用英文、数字、下划线、短横线'
                        download_status['status'] = 'error'
                        download_status['fail_count'] += 1
                        return
                
                downloader = XVideoDownloader(
                    output_dir=output_dir,
                    use_browser_cookies=False,  # 已回退为 cookies.txt 模式
                )
                downloader.progress_hook = progress_callback
                
                success, error_msg = downloader.download_video(url, web_mode=True)
                if success:
                    download_status['status'] = 'success'
                    download_status['message'] = f'下载成功！已保存至: {output_dir}'
                    download_status['success_count'] += 1
                else:
                    download_status['status'] = 'error'
                    if error_msg:
                        download_status['message'] = f'下载失败: {error_msg}'
                    else:
                        download_status['message'] = '下载失败，请检查链接或网络。如果链接有效，可能需要配置auth_token和ct0 Cookie。'
                    download_status['fail_count'] += 1
            except Exception as e:
                download_status['status'] = 'error'
                download_status['message'] = f'下载出错: {str(e)}'
                download_status['fail_count'] += 1
        
        thread = threading.Thread(target=run_download)
        thread.daemon = True
        thread.start()
        
        return jsonify({
            'success': True,
            'message': '开始下载'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'服务器错误: {str(e)}'
        }), 500


@app.route('/api/status')
def get_status():
    """获取下载状态"""
    try:
        # 合并主状态和进度状态
        status = download_status.copy()
        status.update(download_progress)
        # 【终极修复】确保status字段始终为字符串，避免前端解析错误
        if 'status' in status and not isinstance(status['status'], str):
            status['status'] = 'idle'
        return jsonify(status)
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'获取状态失败: {str(e)}'
        }), 500


@app.route('/api/reset')
def reset_status():
    """重置状态"""
    global download_status
    try:
        download_status = {
            'status': 'idle',
            'message': '',
            'progress': 0,
            'current_url': '',
            'download_count': 0,
            'success_count': 0,
            'fail_count': 0
        }
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'重置失败: {str(e)}'
        }), 500


if __name__ == '__main__':
    print("=" * 60)
    print("X(Twitter) 视频下载器 - Web版")
    print("=" * 60)
    print("\n请在浏览器中访问: http://localhost:5000")
    print("按 Ctrl+C 停止服务器")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
