import os
from pathlib import Path
from x_video_downloader import XVideoDownloader

# 测试自定义保存路径
save_path = r"D:\my_videos"

print(f"正在测试保存路径: {save_path}")

# 创建下载器实例
try:
    downloader = XVideoDownloader(
        output_dir=save_path,
        use_browser_cookies=False
    )
    print(f"✓ 下载器初始化成功")
    print(f"✓ 路径已创建: {downloader.output_dir.exists()}")
    
    # 列出目录内容（首次应为空）
    if downloader.output_dir.exists():
        files = list(downloader.output_dir.iterdir())
        print(f"✓ 当前目录文件数: {len(files)}")
        if files:
            print(f"  文件列表: {[f.name for f in files[:3]]}")
    
except Exception as e:
    print(f"✗ 初始化失败: {e}")

print("\n✅ 测试完成！")
