<p align="center">
  <img src="assets/banner.png" alt="Dashcam Viewer" width="100%">
</p>

<h1 align="center">行车记录仪查看器 / Dashcam Viewer</h1>

<p align="center">
  <b>让行车记录仪视频查看更简单。</b><br>
  macOS 上的双路行车记录仪录像查看工具——一个文件里的前置与后置摄像头画面，都能正常看。
</p>

<p align="center">
  <img src="https://img.shields.io/badge/macOS-11.0%2B-black?style=flat-square" alt="macOS 11+">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT 许可证">
</p>

> **本项目是独立开发的第三方软件，与奔驰官方无关。** 它并非梅赛德斯-奔驰
> （Mercedes-Benz）及其关联公司的官方产品，也没有任何合作、授权或隶属关系。项目目前
> 仅以奔驰原厂行车记录仪导出的录像进行测试，其他品牌、其他型号的兼容性尚未全面验证。
> 详见 [系统要求与兼容性](#系统要求与兼容性) 与 [免责声明](#免责声明)。

---

## 项目起源

这个项目只源于一个很具体的问题。

1. **设备。** 我车上装的是**奔驰原厂行车记录仪**。它本身带显示屏，也配有一个独立的摄像头
   组件。这套设备**没有**的是无线传输能力：不支持蓝牙，也不支持 Wi-Fi 把录像传到手机或
   电脑，只能把文件导出到电脑上查看。
2. **文件。** 导出之后，一段录像是单个 MP4，里面带**两条视频轨道**——前置摄像头在第 0 轨，
   后置摄像头在第 1 轨。
3. **卡住的地方。** 用普通播放器打开——QuickTime、IINA、VLC——只能看到前置摄像头。换成
   其他行车记录仪配套的查看软件，结果一样：后置画面要么被直接忽略，要么藏在多数人根本
   找不到的轨道菜单里，没有任何播放器能同时显示前后两路画面。
4. **缺的那件工具。** 我去找奔驰早期为这类摄像头提供的官方电脑端查看软件，但当时没能
   拿到可用的下载版本；手头能找到的资料，也没有真正解决在电脑上查看前后两路录像的问题。
5. **决定自己做。** 录像完整地躺在硬盘上，却没有能正常看完它的工具，所以我决定自己写一个，
   跑在 macOS 上。
6. **开发过程。** 在 **AI 辅助**下，经过多轮需求沟通、代码开发、调整和拿自己录像做的实际
   测试，最终形成了这款 Dashcam Viewer。
7. **开源。** 最初它只是为了解决我自己的实际问题；后来决定按 MIT 协议开源，希望帮助其他
   有相同需求的车主，也希望更懂的人来把它改好。

下面这张就是这个项目所针对的设备。行车记录仪各型号、各年份的配置并不相同，所以本文任何
表述都不应被理解为「所有奔驰原厂记录仪都是这样」。

---

## 它解决了什么

| 这类录像原本的处境 | Dashcam Viewer 的处理 |
|---|---|
| 普通播放器只播双轨文件的前置画面 | 读取文件里的每一条视频轨道，可自由切换 |
| 想换一路，得翻轨道菜单或另开一个软件 | 连体的 **前 / 后** 控件，同一个文件、同一个播放位置 |
| 前后画面无法在同一时刻对比 | **前后同步** 视图左右并排播放，一个按钮同时控制 |
| 从视频里取一张静帧很麻烦 | **保存帧** 把当前画面导成 PNG |
| macOS 上没有为这类文件设计的工具 | 基于 Qt（PySide6）的原生窗口，不是网页套壳 |

---

## 功能

| | |
|---|---|
| **递归扫描文件夹** | 指向存储卡导出的目录，其下所有视频都会被列出。 |
| **单画面** | 单文件播放，用连体的 `前` / `后` 控件切换两条摄像头轨道。 |
| **前后同步** | 左右两个视口，左前置、右后置，同步进退。 |
| **保存帧** | 以视频原始分辨率把当前帧保存为 PNG。 |
| **精确拖动** | 可拖动的时间轴带时间显示，拖动过程中画面保持流畅。 |
| **音量控制** | 每个视口独立音量与静音；后置默认静音，避免两路声音叠成回声。 |
| **硬件解码** | 通过 AVFoundation 走 `QVideoWidget` 播放，依赖里没有 OpenCV 和 NumPy。 |
| **中英双语界面** | 跟随系统语言自动选择，中文系统显示中文。 |
| **快捷键与菜单** | `⌘O` 打开文件夹，`⌘Q` 退出，标准「关于」面板。 |

---

## 软件截图

<p align="center">
  <img src="assets/dashcam-hardware.jpg" alt="奔驰原厂行车记录仪：显示主机与独立摄像头组件" width="720">
</p>

<p align="center">
  <sub>这个项目所针对的硬件：显示主机（右）与独立摄像头组件（左）。</sub>
</p>

**应用界面截图暂未收录。** 仓库里还没有真实运行窗口的截图，这里也不放效果图——README 中
出现的画面应当是真实跑出来的东西。如果你在用 Dashcam Viewer，欢迎把你机器上的窗口截图
提一个 PR 上来。

---

## 系统要求与兼容性

| | |
|---|---|
| **系统** | macOS 11（Big Sur）或更高版本 |
| **运行环境（源码方式）** | Python 3.10+ 与 `PySide6>=6.5` |
| **格式** | `.mp4` `.mov` `.m4v` `.avi` `.mkv` `.ts` `.m2ts` `.3gp` |
| **编码** | 取决于 macOS 的解码能力，H.264 / HEVC 走硬件解码 |
| **开发与测试依据** | 奔驰原厂行车记录仪导出的录像——单个 MP4，前置在第 0 轨，后置在第 1 轨 |
| **尚未验证** | 其他品牌、其他型号的记录仪，以及其他录像组织结构；其兼容性尚未全面验证，也不作任何承诺 |
| **前后分文件的机型** | 前后各存一个文件（`_F` / `_R`、`Front` / `Rear`、`1` / `2` 之类）的设备，双画面会显示同一路。属于已知限制，不是支持的功能 |
| **奔驰相关素材** | 无。仓库不包含、也不派生任何厂商软件、固件、标识或素材 |

**「后」按钮能否切换，取决于两个摄像头是否在同一个文件里作为两条视频轨道存储。** 这是
双录机型最常见的做法，但不是全部——有些机型前后各存一个文件。用 `ffprobe` 可以确认一个
文件里有几条视频轨道，详见 [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md)。

目前唯一经过验证的设备，就是上文那台奔驰原厂行车记录仪；其余情况尚未全面验证：欢迎反馈，
但不作宣称。提 issue 前建议先按兼容性文档用 `ffprobe` 看一眼自己的文件结构。

---

## 安装

### 方式一：DMG（推荐）

1. 到 [Releases](https://github.com/Qibowen-png/mb-dashcam-companion/releases) 下载
   `DashcamViewer-x.y.dmg`
2. 双击 DMG 挂载
3. 双击窗口里的 **Install.command**：它会把 `Dashcam Viewer.app` 拷进
   `/Applications`（已存在旧版本会先移除），用 `xattr -cr` 清掉隔离标记，然后打开应用
4. 应用启动后，自行推出这个磁盘映像——安装脚本不会自动推出

也可以手动安装：把 `Dashcam Viewer.app` 拖进 `/Applications`，首次启动时右键点图标 →
**打开** → 再点「打开」，或在终端执行 `xattr -cr "/Applications/Dashcam Viewer.app"`。

**首次启动**：应用会在 `~/Library/Application Support/Dashcam Viewer` 下建立一个私有
Python 运行环境并安装 PySide6，需要联网一次、约一两分钟；之后每次启动都是秒开。过程日志
写在同目录的 `launcher.log`。

> 应用没有购买苹果开发者证书签名，首次打开会被 Gatekeeper 拦下，`Install.command` 已经
> 替你清掉了标记。如果提示「已损坏」，处理方式见
> [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md#if-macos-says-the-app-is-damaged)。

### 方式二：源码运行

```bash
git clone https://github.com/Qibowen-png/mb-dashcam-companion.git
cd mb-dashcam-companion
python3 -m venv .venv
source .venv/bin/activate
pip install "PySide6>=6.5"
python src/dashcam_viewer.py
```

需要 macOS 11 或更高版本，Python 3.10 或更高版本。

---

## 快速上手

1. 点 **导入文件夹**，选择录像所在文件夹（含子文件夹）
2. 在左侧列表双击一个文件，进入**单画面**播放
3. 用连体的 **前 / 后** 按钮切换前后摄像头
4. 切到 **前后同步** 标签，双击同一个文件，左右两个画面自动出现，绿色按钮同时控制播放
5. 暂停到想要的画面，点 **保存帧** 导出 PNG

每个控件的完整说明：[docs/USAGE.md](docs/USAGE.md)。

---

## 下载

| | |
|---|---|
| **最新版本** | <https://github.com/Qibowen-png/mb-dashcam-companion/releases/latest> |
| **`DashcamViewer-4.0.dmg`** | 安装用磁盘映像，双击 `Install.command` 即可装好 |
| **`DashcamViewer-4.0-app.zip`** | 单独的 `.app`，想自己放置时用 |
| **源码** | `git clone`，或用 Release 页面上自动生成的源码压缩包 |

下载只放在 GitHub Releases。不需要注册账号，没有任何遥测，除 DMG 之外也没有别的东西要装。

---

## 反馈与参与贡献

这个工具的第一版，只为了一个目的：看自己的录像。它本来没打算公开。在它能用之后，我判断
其他车主很可能遇到过同样的坎，所以项目以 MIT 协议开放：可以自由使用、自由 fork，不需要
注册，也没有任何遥测。

代码量不大，靠实际使用来打磨。欢迎提交问题、疑问和 PR，尤其欢迎这些情况：

- 其他品牌、其他型号记录仪的录像
- 前后分两个文件存储的设备
- 少见的编码、帧率或时间戳结构
- 我这边没跑过的 macOS 版本上的界面与打包问题
- 你机器上真实的应用窗口截图

提 issue 时附上一段样例文件的 `ffprobe` 输出，是让兼容性问题能被解决的最快方式。代码改动
请保持 `src/dashcam_viewer.py` 的单文件结构，并避免引入重量级新依赖。

---

## 文档

| 文档 | 内容 |
|---|---|
| [docs/INSTALL.md](docs/INSTALL.md) | 安装、首次启动、卸载 |
| [docs/USAGE.md](docs/USAGE.md) | 每个控件的用法 |
| [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md) | 格式、编码、双轨机制 |
| [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) | 被拦截、无声、黑屏、卡顿 |
| [docs/BUILDING.md](docs/BUILDING.md) | 源码构建、打包、CI、签名 |
| [CHANGELOG.md](CHANGELOG.md) | 版本记录 |

英文说明：[README.md](README.md)

---

## 自己打包

```bash
./packaging/build_app.sh     # 生成 dist/Dashcam Viewer.app
./packaging/make_dmg.sh 4.0  # 生成 dist/DashcamViewer-4.0.dmg
```

常规做法是在 macOS 上执行（DMG 是 UDIF 容器，`hdiutil` 最可靠）。没有 Mac 时，
`packaging/mkdmg.py` 可以在 Linux 上直接生成同样结构的 UDIF 镜像，用法见
[docs/BUILDING.md](docs/BUILDING.md)。

CI 在打 tag 或手动触发时构建应用与 DMG，并挂到对应的 Release 上
（`.github/workflows/build-macos.yml`）。

---

## 项目结构

```
dashcam-viewer/
├── src/dashcam_viewer.py        # 整个应用，单文件
├── packaging/
│   ├── Info.plist              # 应用包信息
│   ├── AppIcon.icns            # 应用图标
│   ├── build_app.sh            # PyInstaller 打包
│   ├── make_dmg.sh             # hdiutil 制作 DMG
│   ├── mkdmg.py                # 无 Mac 环境下的 UDIF 打包
│   └── make_icns.py            # 由 PNG 重新生成 icns
├── docs/                       # 文档
├── assets/                     # 封面、图标与设备实拍
└── .github/workflows/          # CI：构建应用与 DMG 并挂到 Release
```

---

## 免责声明

Dashcam Viewer 是**独立开发的第三方软件**，与 **梅赛德斯-奔驰（Mercedes-Benz）**、
Mercedes-Benz Group AG 及其任何子公司、关联公司、经销商或供应商之间，均不存在官方合作、
授权、赞助或隶属关系。

文中出现「奔驰 / Mercedes-Benz」名称，仅用于说明项目的开发背景与实际适用场景。本仓库
不包含、不派生、也不再分发任何奔驰的软件、固件、标识、素材或保密资料；`assets/` 中的
设备照片为作者本人所有，仅用于说明该背景。相关产品名称与商标归各自权利人所有。

本项目主要基于奔驰原厂行车记录仪导出的视频进行开发和测试。其他品牌、其他型号、其他录像
组织结构尚未全面验证，本仓库中的任何内容都不构成对这些情况的兼容性承诺。

本软件按「现状」提供，不附带任何形式的担保，具体条款以 MIT 许可证为准。使用方式以及
你所选择打开的任何录像，由你自己负责。

---

## 许可证

[MIT](LICENSE) © 2026 Dashcam Viewer contributors

Qt 与 PySide6 版权归 The Qt Company 所有，按 LGPLv3 / GPLv3 分发。
本项目自身不分发任何 Qt 二进制文件。
