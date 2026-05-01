# X(Twitter) 视频下载器 - Web版使用说明

## 📖 简介

这是一个基于Flask的Web界面版本，让您可以更方便地通过浏览器下载X/Twitter平台上的视频和图片内容。

## 🚀 快速开始

### 方式一：使用启动脚本（推荐）

1. 双击运行 `start_web.bat` 文件
2. 等待服务器启动
3. 在浏览器中访问：http://localhost:5000

### 方式二：命令行启动

1. 打开命令行/终端
2. 进入day 10目录
3. 运行命令：`python web_app.py`
4. 在浏览器中访问：http://localhost:5000

## 📋 功能特点

- ✅ 美观的网页界面，类似QQ网页风格
- ✅ 支持视频、图片、GIF下载
- ✅ 实时显示下载进度
- ✅ 下载统计（总计、成功、失败）
- ✅ 支持 x.com 和 twitter.com 两种链接格式
- ✅ 自动保存文件到 x_videos 文件夹

## 💡 使用方法

1. 打开浏览器访问 http://localhost:5000
2. 在输入框中粘贴X/Twitter分享链接
3. 点击"下载"按钮或按回车键
4. 等待下载完成
5. 查看下载统计信息

## 📝 支持的链接格式

- https://x.com/username/status/1234567890
- https://twitter.com/username/status/1234567890

## ⚙️ 技术栈

- **后端**: Python + Flask
- **前端**: HTML + CSS + JavaScript
- **下载引擎**: yt-dlp
- **UI风格**: 参考QQ网页设计

## 🔧 依赖安装

如果启动时提示缺少依赖，请运行：

```bash
pip install -r requirements.txt
```

或单独安装Flask：

```bash
pip install flask
```

## 📁 文件说明

- `web_app.py` - Web应用主程序
- `templates/index.html` - 网页界面模板
- `start_web.bat` - Windows启动脚本
- `x_video_downloader.py` - 下载器核心代码
- `cookies.txt` - Cookie认证文件（可选）
- `x_videos/` - 下载文件保存目录

## ⚠️ 注意事项

1. 首次使用需要安装Flask依赖
2. 部分视频可能需要登录才能下载
3. 请确保网络连接正常
4. 下载的文件保存在 `x_videos` 文件夹中
5. 停止服务器请按 Ctrl+C
6. Cookie文件必须使用Netscape格式（每行7个制表符分隔的字段）
7. 必须同时配置auth_token和ct0两个Cookie才能下载受保护内容

## 🎨 界面预览

网页界面包含以下部分：

- **顶部标题区**: 显示应用名称和简介
- **输入区域**: 输入X/Twitter链接
- **状态显示区**: 显示下载进度和状态
- **统计卡片**: 显示下载统计数据
- **使用提示**: 显示使用说明和注意事项

## 🐛 常见问题

**Q: 无法访问网页？**
A: 请检查服务器是否正常启动，防火墙是否阻止了5000端口。

**Q: 下载失败？**
A: 请检查链接是否有效，网络连接是否正常，部分视频需要Cookie认证。

**Q: 如何停止服务器？**
A: 在命令行窗口按 Ctrl+C 即可停止。

## 📞 技术支持

如遇到问题，请检查：
1. Python版本是否>=3.7
2. 依赖包是否正确安装
3. 端口5000是否被占用
4. 网络连接是否正常

---

**祝您使用愉快！** 🎉
