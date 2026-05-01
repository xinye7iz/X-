"""
安装依赖脚本
运行此脚本自动安装所需的Python包
"""

import subprocess
import sys


def install(package):
    """安装Python包"""
    print(f"\n正在安装 {package}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✓ {package} 安装成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {package} 安装失败: {e}")
        return False


def main():
    print("=" * 60)
    print("X视频下载器 - 依赖安装工具")
    print("=" * 60)
    
    packages = [
        'requests',
        'yt-dlp',
    ]
    
    print("\n即将安装以下依赖:")
    for pkg in packages:
        print(f"  - {pkg}")
    
    choice = input("\n是否继续? (y/n): ").strip().lower()
    
    if choice != 'y':
        print("已取消安装")
        return
    
    success = True
    for package in packages:
        if not install(package):
            success = False
            break
    
    print("\n" + "=" * 60)
    if success:
        print("✓ 所有依赖安装完成！")
        print("\n现在可以运行主程序:")
        print("  python x_video_downloader.py")
        print("\n如需下载需要登录的内容，请配置Cookie:")
        print("  python setup_cookie.py")
    else:
        print("✗ 依赖安装失败，请检查:")
        print("  1. 网络连接是否正常")
        print("  2. 是否有管理员权限")
        print("  3. pip是否已正确安装")
    print("=" * 60)


if __name__ == "__main__":
    main()
