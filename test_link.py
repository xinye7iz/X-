"""
测试X分享链接是否有效
在使用下载器之前，先用此脚本检查链接
"""

import requests


def check_link(url):
    """
    检查X分享链接是否有效
    
    Args:
        url: X分享链接
        
    Returns:
        bool: 链接是否有效
    """
    print(f"\n正在检查链接: {url}")
    print("-" * 60)
    
    # 清理URL，移除参数
    clean_url = url.split('?')[0]
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        }
        
        response = requests.get(clean_url, headers=headers, timeout=10, allow_redirects=True)
        
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            print("✓ 链接有效，可以访问")
            
            # 检查页面内容
            if 'suspended' in response.text.lower() or 'account suspended' in response.text.lower():
                print("\n⚠️  警告: 该账号已被暂停")
                print("   无法下载该推文视频")
                return False
            
            if 'this tweet is unavailable' in response.text.lower():
                print("\n⚠️  警告: 该推文不可用")
                print("   可能已被删除")
                return False
            
            return True
            
        elif response.status_code == 404:
            print("✗ 链接无效 - 推文不存在")
            print("   可能已被删除")
            return False
            
        elif response.status_code == 403:
            print("✗ 链接无效 - 需要登录")
            print("   该推文可能是私密内容")
            return False
            
        else:
            print(f"✗ 链接无效 - 状态码: {response.status_code}")
            return False
            
    except requests.exceptions.Timeout:
        print("✗ 检查超时 - 网络连接问题")
        return False
    except requests.exceptions.ConnectionError:
        print("✗ 连接错误 - 请检查网络")
        return False
    except Exception as e:
        print(f"✗ 检查失败: {e}")
        return False


def main():
    print("=" * 60)
    print("X分享链接有效性检查工具")
    print("=" * 60)
    
    print("\n请输入要检查的X分享链接:")
    url = input("\n链接: ").strip()
    
    if not url:
        print("✗ 链接不能为空")
        return
    
    # 检查链接
    is_valid = check_link(url)
    
    print("\n" + "=" * 60)
    if is_valid:
        print("✓ 链接有效，可以使用下载器下载视频")
        print("\n运行以下命令开始下载:")
        print("  python x_video_downloader.py")
    else:
        print("✗ 链接无效，无法下载")
        print("\n建议:")
        print("  1. 在浏览器中打开链接确认状态")
        print("  2. 尝试其他有效的X分享链接")
        print("  3. 确认账号是否被暂停")
    print("=" * 60)


if __name__ == "__main__":
    main()
