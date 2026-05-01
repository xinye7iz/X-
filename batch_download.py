"""
批量下载X平台视频示例
演示如何批量下载多个X分享链接中的视频
"""

from x_video_downloader import XVideoDownloader


def batch_download():
    """批量下载视频"""
    
    # 创建下载器
    downloader = XVideoDownloader(output_dir="x_videos_batch")
    
    # 示例链接列表（替换为你的实际链接）
    urls = [
        # "https://x.com/username/status/1234567890",
        # "https://twitter.com/username/status/0987654321",
    ]
    
    if not urls:
        print("请在代码中添加要下载的链接")
        print("格式: urls = ['链接1', '链接2', ...]")
        return
    
    print(f"\n共找到 {len(urls)} 个链接待下载\n")
    print("=" * 60)
    
    success_count = 0
    fail_count = 0
    
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] 处理: {url}")
        print("-" * 60)
        
        if downloader.download_video(url):
            success_count += 1
        else:
            fail_count += 1
    
    print("\n" + "=" * 60)
    print(f"批量下载完成！")
    print(f"成功: {success_count} 个")
    print(f"失败: {fail_count} 个")
    print(f"保存位置: {downloader.output_dir.absolute()}")
    print("=" * 60)


if __name__ == "__main__":
    batch_download()
