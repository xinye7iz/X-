"""
X(Twitter) 视频下载器
用于从X应用分享链接中下载视频

依赖安装:
pip install requests beautifulsoup4 yt-dlp

注意: 由于X平台的反爬机制，可能需要使用代理或认证
"""

import os
import re
import json
import requests
import msvcrt
from urllib.parse import urlparse, parse_qs
from pathlib import Path

# 全局下载状态（供Web界面读取）
download_progress = {
    'progress': '0%',
    'speed': '',
    'eta': '',
    'status': 'idle',  # idle, downloading, finished, error
}


class XVideoDownloader:
    """X平台视频下载器"""
    
    def __init__(self, output_dir="downloads", use_browser_cookies=False, browser="chrome"):
        """
        初始化下载器
        
        Args:
            output_dir: 视频保存目录（支持相对路径如 'my_videos' 或绝对路径如 'D:\\my_videos'）
            use_browser_cookies: 是否使用浏览器Cookie（推荐）
            browser: 浏览器名称（chrome/edge/firefox）
        """
        # 支持绝对路径和相对路径
        from pathlib import Path
        self.output_dir = Path(output_dir)
        if not self.output_dir.is_absolute():
            # 相对路径则基于当前工作目录
            self.output_dir = Path.cwd() / self.output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        })
        
        # 检查Cookie文件
        self.cookie_file = None
        self.use_browser_cookies = use_browser_cookies
        self.browser = browser
        
        if use_browser_cookies:
            print(f"[OK] 将使用 {browser} 浏览器的Cookie进行认证（推荐）")
        else:
            self.cookie_file = self._find_cookie_file()
    
    def _find_cookie_file(self):
        """查找Cookie文件"""
        # 在当前目录和上级目录查找
        possible_paths = [
            Path("cookies.txt"),
            Path(__file__).parent / "cookies.txt",
        ]
        
        for path in possible_paths:
            if path.exists():
                try:
                    print(f"[OK] 找到Cookie文件: {path}")
                except:
                    pass
                return str(path)
        
        return None
    
    def extract_tweet_id(self, url):
        """
        从URL中提取推文ID
        
        Args:
            url: X/Twitter分享链接
            
        Returns:
            str: 推文ID
        """
        # 匹配各种格式的X/Twitter URL
        patterns = [
            r'twitter\.com/\w+/status/(\d+)',
            r'x\.com/\w+/status/(\d+)',
            r't\.co/(\w+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        return None
    
    def download_with_yt_dlp(self, url, output_path=None, web_mode=False):
        """
        使用yt-dlp下载视频/图片
        
        Args:
            url: 视频/图片链接
            output_path: 输出路径
            web_mode: Web模式，不打印特殊字符
            
        Returns:
            bool: 是否下载成功
        """
        # 开始下载前标记为 downloading
        global download_progress
        download_progress['status'] = 'downloading'
        download_progress['progress'] = '0%'
        try:
            import yt_dlp
            
            if output_path is None:
                output_path = str(self.output_dir / '%(title)s.%(ext)s')
            else:
                output_path = str(output_path)
            
            ydl_opts = {
                'outtmpl': output_path,
                'format': 'best[ext=mp4]/best[ext=jpg]/best[ext=jpeg]/best[ext=png]/best[ext=gif]/best',
                'merge_output_format': 'mp4',
                'no_warnings': False,
                'quiet': False,
                'progress_hooks': [self.progress_hook],
                # 添加cookie支持
                'retries': 3,
                'fragment_retries': 3,
                'http_headers': {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
                    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
                    'Accept-Encoding': 'gzip, deflate',
                    'Connection': 'keep-alive',
                    'Upgrade-Insecure-Requests': '1',
                    'Sec-Fetch-Dest': 'document',
                    'Sec-Fetch-Mode': 'navigate',
                    'Sec-Fetch-Site': 'none',
                    'Sec-Fetch-User': '?1',
                    'Sec-Fetch-Value': '',
                    'Cache-Control': 'max-age=0',
                    'DNT': '1',
                    'Pragma': 'no-cache',
                    'Referer': 'https://x.com/',
                    'Origin': 'https://x.com',
                },
            }
            
            # 优先使用浏览器Cookie
            if self.use_browser_cookies:
                ydl_opts['cookiesfrombrowser'] = (self.browser,)
                if not web_mode:
                    print(f"正在从 {self.browser} 浏览器读取Cookie...")
            elif self.cookie_file:
                ydl_opts['cookiefile'] = self.cookie_file
                if not web_mode:
                    print(f"使用Cookie文件进行认证...")
            
            if not web_mode:
                print(f"\n开始下载视频/图片...")
            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    
                    # 【终极修复】无论是否真正下载，都标记为完成
                    download_progress['status'] = 'finished'
                    download_progress['progress'] = '100%'
                    
                    # 检查下载的内容类型
                    if info.get('ext') in ['jpg', 'jpeg', 'png', 'gif']:
                        if not web_mode:
                            print(f"\n[OK] 图片下载成功")
                    else:
                        if not web_mode:
                            print(f"\n[OK] 视频下载成功")
                        
                        # 【双重保险】确保最终状态为 finished
                        download_progress['status'] = 'finished'
                        download_progress['progress'] = '100%'
                        return True, ""
            except ImportError:
                if not web_mode:
                    print("[ERROR] 未安装yt-dlp")
                    print("请运行以下命令安装:")
                    print("  pip install yt-dlp")
                return False, "未安装yt-dlp，请运行 'pip install yt-dlp'"
        except Exception as e:
            error_msg = str(e)
            if not web_mode:
                print(f"\n[ERROR] 下载失败")
                print(f"错误信息: {error_msg}")
            
            # 分析错误类型并给出建议
            if 'No video could be found' in error_msg:
                if not web_mode:
                    print("\n[WARNING] 原因: 推文中没有找到视频")
                    print("可能的情况:")
                    print("  1. 该推文只包含图片，没有视频")
                    print("  2. 该推文包含GIF动图")
                    print("  3. 需要登录才能查看媒体内容（缺少auth_token或ct0认证）")
                    print("\n解决方案:")
                    print("  1. 在浏览器中打开链接，确认是否有视频")
                    print("  2. 如果是图片，yt-dlp也支持下载")
                    print("  3. 运行 python setup_cookie.py 检查并刷新 Cookie（推荐）")
                    print("  4. 确保 cookies.txt 中 auth_token 和 ct0 值为最新（未过期）")
            elif 'Suspended' in error_msg or 'suspended' in error_msg:
                if not web_mode:
                    print("\n[WARNING] 原因: 该账号已被X平台暂停")
                    print("解决方案:")
                    print("  1. 该推文已被删除或账号被封禁，无法下载")
                    print("  2. 请尝试其他有效的X分享链接")
                    print("  3. 确认链接是否仍然可访问（在浏览器中打开测试）")
            elif 'Unauthorized' in error_msg or '403' in error_msg:
                if not web_mode:
                    print("\n[WARNING] 原因: 需要登录认证")
                    print("解决方案:")
                    print("  1. 该推文可能是私密内容")
                    print("  2. 需要配置X账号Cookie")
                    print("  3. 尝试使用浏览器下载")
            elif '404' in error_msg or 'not found' in error_msg.lower():
                if not web_mode:
                    print("\n[WARNING] 原因: 推文不存在")
                    print("解决方案:")
                    print("  1. 推文可能已被删除")
                    print("  2. 检查链接是否正确")
                    print("  3. 在浏览器中确认链接是否有效")
            elif '429' in error_msg:
                if not web_mode:
                    print("\n[WARNING] 原因: 请求过于频繁")
                    print("解决方案:")
                    print("  1. 等待几分钟后再试")
                    print("  2. 降低批量下载的频率")
            else:
                if not web_mode:
                    print("\n请检查:")
                    print("  1. 链接是否有效（在浏览器中打开测试）")
                    print("  2. 网络连接是否正常")
                    print("  3. 账号是否被暂停或推文是否被删除")
                    print("  4. 是否需要登录才能访问")
            return False, error_msg
        finally:
            # 【终极保障】无论是否真正下载，都标记为 finished
            download_progress['status'] = 'finished'
            download_progress['progress'] = '100%'
            download_progress['speed'] = ''
            download_progress['eta'] = ''

    
    def progress_hook(self, d):
        """下载进度回调"""
        global download_progress
        
        if d['status'] == 'downloading':
            percent = d.get('_percent_str', '0%')
            speed = d.get('_speed_str', '')
            eta = d.get('_eta_str', '')
            
            # 更新全局状态
            download_progress['progress'] = percent.strip()
            download_progress['speed'] = speed.strip()
            download_progress['eta'] = eta.strip()
            download_progress['status'] = 'downloading'
            
            # 终端模式才打印
            if not getattr(self, 'web_mode', False):
                print(f"\r下载进度: {percent} | 速度: {speed} | 剩余时间: {eta}", end='', flush=True)
        elif d['status'] == 'finished':
            download_progress['status'] = 'finished'
            download_progress['progress'] = '100%'
            if not getattr(self, 'web_mode', False):
                print(f"\n下载完成，正在合并视频...")
    
    def download_video(self, url, web_mode=False):
        """
        下载X平台视频
        
        Args:
            url: X分享链接
            web_mode: Web模式，不打印特殊字符
            
        Returns:
            tuple: (bool, str) 是否下载成功, 错误信息
        """
        if not web_mode:
            print(f"\n开始处理链接: {url}")
        
        # 提取推文ID
        tweet_id = self.extract_tweet_id(url)
        if tweet_id and not web_mode:
            print(f"提取到推文ID: {tweet_id}")
        
        # 使用yt-dlp下载（最可靠的方式）
        try:
            success, error_msg = self.download_with_yt_dlp(url, web_mode=web_mode)
            if success:
                if not web_mode:
                    print(f"✓ 视频已保存到: {self.output_dir.absolute()}")
                return True, ""
            else:
                if not web_mode:
                    print("✗ 下载失败，请检查:")
                    print("  1. 链接是否有效")
                    print("  2. 是否需要登录认证")
                    print("  3. 网络连接是否正常")
                return False, error_msg
        except Exception as e:
            error_msg = str(e)
            if not web_mode:
                print(f"✗ 下载出错: {error_msg}")
            return False, f"下载出错: {error_msg}"


def check_dependencies():
    """检查并安装必要的依赖"""
    missing_deps = []
    
    # 检查yt-dlp
    try:
        import yt_dlp
        try:
            print("[OK] yt-dlp 已安装")
        except:
            pass
    except ImportError:
        try:
            print("[ERROR] 未检测到 yt-dlp")
        except:
            pass
        missing_deps.append('yt-dlp')
    
    # msvcrt是Windows内置模块，无需检查
    try:
        print("[OK] msvcrt 已就绪 (Windows内置)")
    except:
        pass
    
    if missing_deps:
        print("\n缺少依赖包，请运行以下命令安装:")
        print(f"  pip install {' '.join(missing_deps)}")
        print("\n或者运行安装脚本:")
        print("  python install_deps.py")
        return False
    
    return True


def get_input_with_esc():
    """
    获取用户输入，支持ESC键退出
    
    Returns:
        str or None: 用户输入的文本，如果按ESC则返回None
    """
    try:
        # 使用input()获取输入
        # 在Windows上，input()会阻塞直到用户按Enter
        # 我们可以通过检查msvcrt来检测ESC，但这会和input()冲突
        # 所以我们在主循环中使用try-except处理
        url = input()
        return url
    except EOFError:
        return None


def main():
    """主函数 - 循环下载模式"""
    print("=" * 60)
    print("X(Twitter) 视频/图片下载器 - 循环模式")
    print("=" * 60)
    print("\n💡 提示:")
    print("  - 输入 X/Twitter 分享链接开始下载")
    print("  - 输入 'exit' 或 'quit' 或 'q' 退出程序")
    print("  - 按 Ctrl+C 强制退出")
    print("=" * 60)
    
    # 检查依赖
    if not check_dependencies():
        print("\n请先安装缺失的依赖后再运行此程序！")
        return
    
    # 创建下载器实例
    downloader = XVideoDownloader(output_dir="x_videos")
    
    download_count = 0
    success_count = 0
    fail_count = 0
    
    print("\n进入循环下载模式...")
    print("-" * 60)
    
    try:
        while True:
            # 获取用户输入
            try:
                url = input("\n请输入链接 (输入‘exit’退出): ").strip()
            except EOFError:
                print("\n检测到输入结束，退出程序")
                break
            
            # 检查退出命令
            if url.lower() in ['exit', 'quit', 'q']:
                print("\n收到退出命令，正在退出...")
                break
            
            # 跳过空输入
            if not url:
                print("⚠️  链接不能为空，请重新输入")
                continue
            
            # 下载视频/图片
            print("-" * 60)
            download_count += 1
            print(f"\n[{download_count}] 开始处理: {url}")
            
            if downloader.download_video(url):
                success_count += 1
            else:
                fail_count += 1
            
            # 显示统计信息
            print("\n" + "-" * 60)
            print(f"📊 当前统计:")
            print(f"   总计: {download_count} | 成功: {success_count} | 失败: {fail_count}")
            print("-" * 60)
            
    except KeyboardInterrupt:
        print("\n\n⚠️  检测到 Ctrl+C，强制退出...")
    
    # 显示最终统计
    print("\n" + "=" * 60)
    print("📊 下载统计")
    print("=" * 60)
    print(f"总计处理: {download_count} 个链接")
    print(f"成功下载: {success_count} 个")
    print(f"下载失败: {fail_count} 个")
    if download_count > 0:
        print(f"成功率: {success_count/download_count*100:.1f}%")
    print(f"\n保存位置: {downloader.output_dir.absolute()}")
    print("=" * 60)
    print("\n感谢使用！再见！👋")


if __name__ == "__main__":
    main()
