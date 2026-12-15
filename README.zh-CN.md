# 行车记录仪查看器

<p align="center">
  <img src="assets/icon-1024.png" width="120" alt="App icon">
</p>

macOS 上的行车记录仪录像查看工具。**一个文件里含前后两路画面时，可以一键切换前/后摄像头，也可以左右同屏同步播放**，还能导出当前帧为 PNG。

界面支持中英文，跟随系统语言；中文系统下自动显示中文。

完整英文文档见 [README.md](README.md)。

---

## 为什么做这个

很多双录行车记录仪把前后两路画面存在**同一个 MP4 的两个视频轨道**里。QuickTime 只播第一轨，VLC 要在菜单里翻轨道切换，没有工具能让你把前后画面同时并排看。

这个工具就做这几件事：

- **前 / 后一键切换** —— 同一个文件，点一下换一路
- **前后同屏同步** —— 左右两个画面同时播，一个按钮控制
- **保存当前帧** —— 导出全分辨率 PNG，不是窗口截图
- **硬件解码** —— 走 VideoToolbox，4K 也流畅
- **开箱即用** —— 下载 DMG，拖进应用程序即可

---

## 安装

### 方式一：DMG（推荐）

1. 到 [Releases](https://github.com/Qibowen-png/mb-dashcam-companion/releases) 下载 `DashcamViewer-x.y.dmg`
2. 打开 DMG，把 **Dashcam Viewer** 拖进「应用程序」
3. **首次启动**：右键点图标 → 打开 → 再点「打开」（未做苹果公证，需手动放行一次）

如果提示「已损坏」，在终端执行一次：

```bash
xattr -dr com.apple.quarantine "/Applications/Dashcam Viewer.app"
```

### 方式二：源码运行

```bash
git clone https://github.com/Qibowen-png/mb-dashcam-companion.git
cd mb-dashcam-companion
python3 -m venv .venv
source .venv/bin/activate
pip install "PySide6>=6.5"
python src/dashcam_viewer.py
```

需要 macOS 11+ 与 Python 3.10+。

---

## 快速上手

1. 点 **导入文件夹**，选择录像所在文件夹（含子文件夹）
2. 在左侧列表双击一个文件，进入**单画面**播放
3. 用连体的 **前 / 后** 按钮切换前后摄像头
4. 切到 **前后同步** 标签，双击同一个文件，左右两个画面自动出现，绿色按钮同时控制播放
5. 暂停到想要的画面，点 **保存帧** 导出 PNG

---

## 兼容性（重点）

**格式**：`.mp4` `.mov` `.m4v` `.avi` `.mkv` `.ts` `.m2ts` `.3gp`
**编码**：取决于 macOS 的解码能力，H.264 / HEVC 走硬件解码。

**「后」按钮能否切换，取决于两个摄像头是否在同一个文件里作为两条视频轨道存储。** 这是双录机型最常见的做法，但不是全部——有些机型前后各存一个文件。用 `ffprobe` 可以确认一个文件里有几条视频轨道，详见 [英文兼容性说明](docs/COMPATIBILITY.md)。

---

## 自己打包

```bash
./packaging/build_app.sh     # 生成 dist/Dashcam Viewer.app
./packaging/make_dmg.sh 4.0  # 生成 dist/DashcamViewer-4.0.dmg
```

必须在 macOS 上执行：DMG 是 UDIF 容器，只有 `hdiutil` 能正确生成。

---

## 文档

| 文档 | 内容 |
|---|---|
| [docs/INSTALL.md](docs/INSTALL.md) | 安装、首次启动、卸载 |
| [docs/USAGE.md](docs/USAGE.md) | 每个控件的用法 |
| [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md) | 格式、编码、双轨机制 |
| [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) | 被拦截、无声、黑屏、卡顿 |
| [docs/BUILDING.md](docs/BUILDING.md) | 源码构建、打包、CI、签名 |

---

## 许可证

[MIT](LICENSE)
