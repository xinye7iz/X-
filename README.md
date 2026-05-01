# X(Twitter) 视频下载器

从X应用分享链接中下载视频的工具

## 📋 功能特性

- ✅ 支持单个视频下载
- ✅ **支持循环下载模式**
- ✅ 支持批量下载
- ✅ 显示下载进度
- ✅ 自动提取视频最高质量
- ✅ 支持x.com和twitter.com链接
- ✅ 智能错误提示
- ✅ 实时下载统计

## 🚀 快速开始

### 1. 安装依赖（首次使用）

**方式一：使用安装脚本（推荐）**
```bash
python install_deps.py
```

**方式二：手动安装**
```bash
pip install -r requirements.txt
```

**方式三：单独安装**
```bash
pip install yt-dlp requests
```

### 2. 运行程序

**循环下载模式（推荐）：**
```bash
python x_video_downloader.py
```
- 持续输入链接下载，无需重复启动程序
- 输入 `exit`、`quit` 或 `q` 退出
- 按 `Ctrl+C` 强制退出
- 实时显示下载统计

**配置Cookie（可选，用于下载需要登录的内容）：**
```bash
python setup_cookie.py
```
- 按照提示获取并配置Cookie
- 配置后可以下载私密内容

**下载单个视频：**
运行程序后输入一个链接即可。

**批量下载视频：**
1. 编辑 `batch_download.py` 文件
2. 在 `urls` 列表中添加链接
3. 运行：
```bash
python batch_download.py
```

## 📖 使用示例

### 示例1：循环下载视频

```
============================================================
X(Twitter) 视频/图片下载器 - 循环模式
============================================================

💡 提示:
  - 输入 X/Twitter 分享链接开始下载
  - 输入 'exit' 或 'quit' 或 'q' 退出程序
  - 按 Ctrl+C 强制退出
============================================================
✓ yt-dlp 已安装
✓ keyboard 已安装

进入循环下载模式...
------------------------------------------------------------

请输入链接 (exit退出): https://x.com/user1/status/1234567890
------------------------------------------------------------

[1] 开始处理: https://x.com/user1/status/1234567890

开始下载视频...
下载进度: 45.2% | 速度: 2.50MiB/s | 剩余时间: 00:02
下载完成，正在合并视频...

✓ 视频下载成功
✓ 视频已保存到: D:\Python\PycharmProjects\PythonProject\projects\day 10\x_videos

------------------------------------------------------------
📊 当前统计:
   总计: 1 | 成功: 1 | 失败: 0
------------------------------------------------------------

请输入链接 (exit退出): https://x.com/user2/status/0987654321
------------------------------------------------------------

[2] 开始处理: https://x.com/user2/status/0987654321
...

请输入链接 (exit退出): exit

收到退出命令，正在退出...

============================================================
📊 下载统计
============================================================
总计处理: 2 个链接
成功下载: 2 个
下载失败: 0 个
成功率: 100.0%

保存位置: D:\Python\PycharmProjects\PythonProject\projects\day 10\x_videos
============================================================

感谢使用！再见！👋
```

### 示例2：批量下载

编辑 `batch_download.py`：
```python
urls = [
    "https://x.com/user1/status/1234567890",
    "https://x.com/user2/status/0987654321",
    "https://twitter.com/user3/status/1122334455",
]
```

## 📁 项目结构

```
day 10/
├── x_video_downloader.py    # 主程序（循环下载模式）
├── batch_download.py         # 批量下载示例
├── install_deps.py           # 依赖安装脚本
├── setup_cookie.py           # Cookie配置工具
├── test_link.py              # 链接有效性检查工具
├── requirements.txt          # 依赖列表
├── README.md                 # 使用说明
├── 使用说明.txt              # 快速指南
└── x_videos/                 # 下载的视频保存目录（自动生成）
```

## ⚙️ 配置选项

在 `x_video_downloader.py` 中可以修改：

```python
# 修改保存目录
downloader = XVideoDownloader(output_dir="my_videos")

# 修改下载质量（在download_with_yt_dlp方法中）
'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
```

## ❗ 常见问题

### Q1: 提示"No video could be found"
**原因:** 推文中没有找到视频
**解决：**
- 在浏览器中打开链接，确认是否有视频
- 该推文可能只包含图片
- 如果是图片，yt-dlp也会自动下载
- 某些内容需要登录才能查看，请配置Cookie

### Q2: 提示"未安装yt-dlp"
**解决：** 运行 `python install_deps.py` 或 `pip install yt-dlp`

### Q3: 下载失败或速度慢
**解决：**
- 检查网络连接
- 尝试使用代理
- 确认链接是否有效

### Q4: 视频无法播放
**解决：**
- 确保已安装 ffmpeg（yt-dlp会自动使用）
- 安装命令：`pip install ffmpeg-python`

### Q5: 某些视频无法下载
**说明：**
- 部分视频可能需要登录才能访问
- 私密账户的视频无法下载
- 请遵守X平台的使用条款

### Q6: 如何配置Cookie？
**步骤：**
1. 运行 `python setup_cookie.py`
2. 按照提示获取浏览器中的Cookie（需要从Application -> Cookies标签中获取auth_token和ct0值）
3. 将Cookie值粘贴到 `cookies.txt` 文件的对应位置
4. 确保使用Netscape格式（每行7个制表符分隔的字段）
5. 必须同时配置auth_token和ct0两个Cookie才能下载受保护内容
5. 重新运行下载程序

## 📝 注意事项

1. **版权问题**：仅下载个人使用，请勿用于商业用途
2. **平台规则**：遵守X平台的服务条款
3. **网络要求**：需要稳定的网络连接
4. **存储空间**：确保有足够的磁盘空间

## 🔧 依赖说明

- **yt-dlp**: 强大的视频下载工具（核心依赖）
- **requests**: HTTP请求库
- **msvcrt**: Windows内置模块（无需安装）

## 📞 技术支持

如遇到问题，请检查：
1. Python版本 >= 3.7
2. 依赖是否正确安装
3. 网络连接是否正常
4. 链接格式是否正确
