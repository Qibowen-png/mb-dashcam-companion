#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dashcam Viewer for macOS
========================
A lightweight viewer for dash-cam recordings, built with PySide6.

Features
--------
* Recursive folder scan for video files
* Playback through Qt Multimedia (hardware-accelerated VideoToolbox on macOS)
* Single-view mode with front / rear camera track switching
* Dual-view mode: front track on the left, rear track on the right,
  synchronized play / pause
* Frame export to PNG
* English / Chinese UI, following the system language

License: MIT
"""

import os
import sys
import time
from pathlib import Path

from PySide6.QtCore import Qt, QUrl, QTimer, QLocale
from PySide6.QtGui import QAction, QKeySequence, QIcon
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter,
    QListWidget, QListWidgetItem, QTabWidget, QPushButton, QSlider, QLabel,
    QFileDialog, QMessageBox, QStyle, QSizePolicy,
)
from PySide6.QtMultimedia import (
    QMediaPlayer, QVideoSink, QAudioOutput,
)
from PySide6.QtMultimediaWidgets import QVideoWidget

APP_NAME = "Dashcam Viewer"
APP_VER = "4.0"
ORG_NAME = "dashcam-viewer"

VIDEO_EXTS = {".mp4", ".mov", ".m4v", ".avi", ".mkv", ".ts", ".m2ts", ".3gp"}

# --------------------------------------------------------------------------
# Localization
# --------------------------------------------------------------------------
STRINGS = {
    "en": {
        "app_title": "Dashcam Viewer",
        "tab_single": "  Single view  ",
        "tab_dual": "  Front + Rear  ",
        "front": "Front",
        "rear": "Rear",
        "cam_front": "Front camera",
        "cam_rear": "Rear camera",
        "save_frame": "Save frame",
        "import_dir": "Import folder",
        "add_file": "Add a video file",
        "remove_item": "Remove selected item",
        "sync_play": "Sync play / pause",
        "file_menu": "File",
        "open_dir": "Open recording folder",
        "quit": "Quit",
        "help_menu": "Help",
        "about": "About",
        "about_text": (
            "<b>{name}</b><br>Version {ver}<br><br>"
            "Front / rear track switching, synchronized dual view,<br>"
            "frame export and hardware-accelerated playback."
        ),
        "scanned": "Scan finished: {n} video(s)",
        "added": "{n} file(s) added, {total} in list",
        "remaining": "{n} file(s) in list",
        "no_frame": "Open a video first, then pause on the frame you want.",
        "save_failed_title": "Could not save frame",
        "save_failed_msg": (
            "No video frame was available. Play the clip, pause on the frame "
            "you want, then try again."
        ),
        "write_failed": "Failed to write file: {path}",
        "saved_title": "Saved",
        "no_video": "This video could not be decoded.",
        "select_dir": "Choose the folder with your recordings",
        "select_files": "Choose video files",
        "video_filter": "Video (*.mp4 *.mov *.m4v *.avi *.mkv *.ts *.m2ts *.3gp)",
        "png_filter": "PNG image (*.png)",
        "save_frame_title": "Save current frame",
    },
    "zh": {
        "app_title": "行车记录仪查看器",
        "tab_single": "  单画面  ",
        "tab_dual": "  前后同步  ",
        "front": "前",
        "rear": "后",
        "cam_front": "前摄像头",
        "cam_rear": "后摄像头",
        "save_frame": "保存帧",
        "import_dir": "导入文件夹",
        "add_file": "添加单个视频",
        "remove_item": "删除选中条目",
        "sync_play": "同步播放 / 暂停",
        "file_menu": "文件",
        "open_dir": "打开录像文件夹",
        "quit": "退出",
        "help_menu": "帮助",
        "about": "关于",
        "about_text": (
            "<b>{name}</b><br>版本 {ver}<br><br>"
            "支持前后双轨切换、同步双画面、<br>逐帧导出与硬件解码播放。"
        ),
        "scanned": "扫描完成：{n} 个录像",
        "added": "已添加 {n} 个文件，共 {total} 个",
        "remaining": "剩余 {n} 个文件",
        "no_frame": "请先打开视频并暂停在想要的位置",
        "save_failed_title": "保存帧失败",
        "save_failed_msg": "未能取到画面帧。请先播放，暂停在想要的位置后再试。",
        "write_failed": "写入失败：{path}",
        "saved_title": "已保存",
        "no_video": "无法解析该视频",
        "select_dir": "选择录像文件夹",
        "select_files": "选择视频文件",
        "video_filter": "视频 (*.mp4 *.mov *.m4v *.avi *.mkv *.ts *.m2ts *.3gp)",
        "png_filter": "PNG 图片 (*.png)",
        "save_frame_title": "保存当前帧",
    },
}

LANG = "en"


def detect_lang():
    override = os.environ.get("DASHCAM_LANG", "").strip().lower()
    if override.startswith("zh"):
        return "zh"
    if override.startswith("en"):
        return "en"
    name = QLocale.system().name()          # e.g. "zh_CN", "en_US"
    return "zh" if name.lower().startswith("zh") else "en"


def tr(key, **kw):
    table = STRINGS.get(LANG) or STRINGS["en"]
    text = table.get(key) or STRINGS["en"].get(key, key)
    return text.format(**kw) if kw else text


def resource_path(*parts):
    """Path to a bundled resource, valid both from source and inside a .app."""
    base = getattr(sys, "_MEIPASS", None)
    if base:
        return os.path.join(base, *parts)
    here = Path(__file__).resolve().parent
    for cand in (here, here.parent / "packaging", here.parent.parent / "packaging"):
        if cand.joinpath(*parts).exists():
            return str(cand.joinpath(*parts))
    return str(here.joinpath(*parts))


def fmt_ms(ms):
    if ms is None or ms < 0:
        ms = 0
    s = int(ms / 1000)
    if s >= 3600:
        return f"{s // 3600}:{(s % 3600) // 60:02d}:{s % 60:02d}"
    return f"{s // 60:02d}:{s % 60:02d}"


# --------------------------------------------------------------------------
# Playback panel
# --------------------------------------------------------------------------
class VideoPanel(QWidget):
    """A video viewport with transport controls and front / rear track switching."""

    def __init__(self, parent=None, show_cam_buttons=True, default_track=0,
                 title_key="", audio_on=True):
        super().__init__(parent)
        self._want_track = default_track
        self._seeking = False
        self._grab_player = None
        self._audio_on = audio_on

        self._player = QMediaPlayer(self)
        self._audio = QAudioOutput(self)
        self._audio.setVolume(1.0)
        self._player.setAudioOutput(self._audio)
        self._audio.setMuted(not audio_on)

        self._view = QVideoWidget(self)
        self._view.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
        self._view.setMinimumSize(320, 200)
        self._view.setStyleSheet("background:#000;border-radius:10px;")
        self._player.setVideoOutput(self._view)

        self._title = QLabel(tr(title_key) if title_key else "")
        self._title.setObjectName("caption")
        self._title.setVisible(bool(title_key))

        self._play_btn = QPushButton()
        self._play_btn.setIcon(self.style().standardIcon(QStyle.SP_MediaPlay))
        self._play_btn.setObjectName("circleBtn")
        self._play_btn.setFixedSize(42, 42)
        self._play_btn.clicked.connect(self.toggle_play)

        self._pos_slider = QSlider(Qt.Horizontal)
        self._pos_slider.setRange(0, 1000)
        self._pos_slider.setMinimumWidth(160)
        self._pos_slider.sliderPressed.connect(self._seek_start)
        self._pos_slider.sliderReleased.connect(self._seek_end)
        self._pos_slider.sliderMoved.connect(self._seek_move)

        self._time_label = QLabel("00:00 / 00:00")
        self._time_label.setFixedWidth(104)
        self._time_label.setAlignment(Qt.AlignCenter)

        self._btn_front = QPushButton(tr("front"))
        self._btn_front.setCheckable(True)
        self._btn_front.setChecked(default_track == 0)
        self._btn_front.setObjectName("segLeft")
        self._btn_front.setFixedSize(48, 30)
        self._btn_front.clicked.connect(lambda: self.switch_cam(0))

        self._btn_rear = QPushButton(tr("rear"))
        self._btn_rear.setCheckable(True)
        self._btn_rear.setChecked(default_track == 1)
        self._btn_rear.setObjectName("segRight")
        self._btn_rear.setFixedSize(48, 30)
        self._btn_rear.clicked.connect(lambda: self.switch_cam(1))

        self._save_btn = QPushButton(tr("save_frame"))
        self._save_btn.clicked.connect(self.save_frame)

        self._vol_btn = QPushButton("🔊")
        self._vol_btn.setObjectName("iconBtn")
        self._vol_btn.setFixedSize(30, 30)
        self._vol_btn.clicked.connect(self._toggle_mute)

        self._vol_slider = QSlider(Qt.Horizontal)
        self._vol_slider.setRange(0, 100)
        self._vol_slider.setValue(100)
        self._vol_slider.setFixedWidth(70)
        self._vol_slider.valueChanged.connect(self._on_vol)
        self._last_vol = 100

        bar = QHBoxLayout()
        bar.setContentsMargins(6, 6, 6, 6)
        bar.setSpacing(8)
        bar.addWidget(self._play_btn)
        bar.addWidget(self._pos_slider, 1)
        bar.addWidget(self._time_label)
        if show_cam_buttons:
            bar.addWidget(self._btn_front)
            bar.addWidget(self._btn_rear)
        bar.addWidget(self._save_btn)
        if audio_on:
            bar.addWidget(self._vol_btn)
            bar.addWidget(self._vol_slider)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self._title)
        layout.addWidget(self._view, 1)
        layout.addLayout(bar)

        self._player.positionChanged.connect(self._on_pos)
        self._player.durationChanged.connect(self._on_dur)
        self._player.playbackStateChanged.connect(self._on_state)
        self._player.mediaStatusChanged.connect(self._on_status)

    # ---------------- playback control
    def load(self, path, autoplay=True):
        self._player.setSource(QUrl.fromLocalFile(path))
        if autoplay:
            self._player.play()
        self._apply_track(self._want_track)

    def play(self):
        self._player.play()

    def pause(self):
        self._player.pause()

    def stop(self):
        self._player.stop()

    def is_playing(self):
        return self._player.playbackState() == QMediaPlayer.PlayingState

    def toggle_play(self):
        if self.is_playing():
            self._player.pause()
        else:
            self._player.play()

    def seek(self, ms):
        self._player.setPosition(ms)

    def track_count(self):
        return len(self._player.videoTracks())

    # ---------------- front / rear camera track
    def switch_cam(self, index):
        self.set_track_silent(index)

    def set_track_silent(self, index):
        self._want_track = index
        self._btn_front.setChecked(index == 0)
        self._btn_rear.setChecked(index == 1)
        self._apply_track(index, tries=8)

    def _apply_track(self, index, tries=8):
        self._want_track = index
        self._try_track(index, tries)

    def _try_track(self, index, tries):
        if not hasattr(self._player, "setActiveVideoTrack"):
            return
        tracks = self._player.videoTracks()
        if index < len(tracks):
            try:
                self._player.setActiveVideoTrack(index)
            except Exception:
                pass
            return
        if tries > 0:
            QTimer.singleShot(400, lambda: self._try_track(index, tries - 1))

    # ---------------- seeking
    def _seek_start(self):
        self._seeking = True

    def _seek_move(self, value):
        total = self._player.duration()
        if total > 0:
            self._time_label.setText(
                f"{fmt_ms(total * value / 1000)} / {fmt_ms(total)}")

    def _seek_end(self):
        value = self._pos_slider.value()
        total = self._player.duration()
        self._seeking = False
        if total > 0:
            self._player.setPosition(int(total * value / 1000))

    def _on_pos(self, ms):
        if self._seeking:
            return
        total = self._player.duration()
        if total > 0:
            self._pos_slider.setValue(int(ms * 1000 / total))
        self._time_label.setText(f"{fmt_ms(ms)} / {fmt_ms(total)}")

    def _on_dur(self, total):
        self._time_label.setText(f"{fmt_ms(0)} / {fmt_ms(total)}")

    def _on_state(self, state):
        icon = (QStyle.SP_MediaPause if state == QMediaPlayer.PlayingState
                else QStyle.SP_MediaPlay)
        self._play_btn.setIcon(self.style().standardIcon(icon))

    def _on_status(self, status):
        if status == QMediaPlayer.InvalidMedia:
            self._title.setText("⚠️ " + tr("no_video"))
            self._title.setVisible(True)

    # ---------------- audio
    def _on_vol(self, value):
        self._audio.setVolume(value / 100.0)
        self._vol_btn.setText("🔇" if value == 0 else ("🔉" if value < 50 else "🔊"))
        self._last_vol = value

    def _toggle_mute(self):
        if self._vol_slider.value() > 0:
            self._last_vol = self._vol_slider.value()
            self._vol_slider.setValue(0)
        else:
            self._vol_slider.setValue(self._last_vol or 80)

    # ---------------- frame export
    def save_frame(self):
        if self._player.source().isEmpty():
            QMessageBox.information(self, tr("save_frame_title"), tr("no_frame"))
            return

        position = max(0, self._player.position())
        was_playing = self.is_playing()
        if was_playing:
            self._player.pause()

        grabber = QMediaPlayer(self)
        sink = QVideoSink(self)
        grabber.setVideoSink(sink)
        self._grab_player = grabber
        done = {"flag": False}

        def finish(image=None):
            if done["flag"]:
                return
            done["flag"] = True
            try:
                sink.videoFrameChanged.disconnect(on_frame)
            except Exception:
                pass
            grabber.stop()
            grabber.deleteLater()
            self._grab_player = None
            if was_playing:
                self._player.play()
            if image is None or image.isNull():
                QMessageBox.warning(self, tr("save_failed_title"),
                                    tr("save_failed_msg"))
                return
            default = Path.home() / "Desktop" / \
                f"frame_{time.strftime('%Y%m%d_%H%M%S')}.png"
            path, _ = QFileDialog.getSaveFileName(
                self, tr("save_frame_title"), str(default), tr("png_filter"))
            if not path:
                return
            if not path.lower().endswith(".png"):
                path += ".png"
            if image.save(path, "PNG"):
                QMessageBox.information(self, tr("saved_title"), path)
            else:
                QMessageBox.warning(self, tr("save_failed_title"),
                                    tr("write_failed", path=path))

        def on_frame(frame):
            if not frame.isValid():
                return
            image = frame.toImage()
            if image.isNull():
                return
            finish(image)

        def on_status(status):
            if status in (QMediaPlayer.LoadedMedia, QMediaPlayer.BufferedMedia):
                grabber.setPosition(position)
                grabber.play()

        grabber.mediaStatusChanged.connect(on_status)
        sink.videoFrameChanged.connect(on_frame)
        QTimer.singleShot(5000, lambda: finish(None))
        grabber.setSource(self._player.source())


# --------------------------------------------------------------------------
# Main window
# --------------------------------------------------------------------------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{tr('app_title')}  {APP_VER}")
        self.resize(1280, 780)
        self.setMinimumSize(960, 600)

        # ---- sidebar (fixed width, so playback never shifts the layout)
        sidebar = QWidget()
        sidebar.setFixedWidth(250)
        side_lay = QVBoxLayout(sidebar)
        side_lay.setContentsMargins(10, 10, 10, 10)
        side_lay.setSpacing(8)

        top_bar = QHBoxLayout()
        top_bar.setSpacing(6)
        self.btn_import = QPushButton(tr("import_dir"))
        self.btn_import.setObjectName("primaryBtn")
        self.btn_import.clicked.connect(self.open_dir)
        self.btn_add = QPushButton("＋")
        self.btn_add.setToolTip(tr("add_file"))
        self.btn_add.setFixedSize(36, 34)
        self.btn_add.clicked.connect(self.add_file)
        self.btn_del = QPushButton("－")
        self.btn_del.setToolTip(tr("remove_item"))
        self.btn_del.setFixedSize(36, 34)
        self.btn_del.clicked.connect(self.remove_selected)
        top_bar.addWidget(self.btn_import, 1)
        top_bar.addWidget(self.btn_add)
        top_bar.addWidget(self.btn_del)
        side_lay.addLayout(top_bar)

        self.file_list = QListWidget()
        self.file_list.setUniformItemSizes(True)
        self.file_list.itemDoubleClicked.connect(self._on_double_click)
        side_lay.addWidget(self.file_list, 1)

        # ---- tabs
        self.tabs = QTabWidget()

        self.single = VideoPanel(show_cam_buttons=True, default_track=0)
        self.tabs.addTab(self.single, tr("tab_single"))

        self.cmp_front = VideoPanel(show_cam_buttons=False, default_track=0,
                                    title_key="cam_front", audio_on=True)
        self.cmp_rear = VideoPanel(show_cam_buttons=False, default_track=1,
                                   title_key="cam_rear", audio_on=False)
        for panel in (self.cmp_front, self.cmp_rear):
            panel.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Expanding)

        cmp_split = QSplitter(Qt.Horizontal)
        cmp_split.addWidget(self.cmp_front)
        cmp_split.addWidget(self.cmp_rear)
        cmp_split.setHandleWidth(1)
        cmp_split.setChildrenCollapsible(False)
        cmp_split.setStretchFactor(0, 1)
        cmp_split.setStretchFactor(1, 1)
        cmp_split.setSizes([600, 600])

        dual = QWidget()
        dual_lay = QVBoxLayout(dual)
        dual_lay.setContentsMargins(8, 8, 8, 8)
        dual_lay.setSpacing(8)
        dual_lay.addWidget(cmp_split, 1)
        sync_btn = QPushButton(tr("sync_play"))
        sync_btn.setObjectName("syncBtn")
        sync_btn.setFixedHeight(40)
        sync_btn.clicked.connect(self._sync_play)
        dual_lay.addWidget(sync_btn)
        self.tabs.addTab(dual, tr("tab_dual"))

        # ---- splitter
        split = QSplitter(Qt.Horizontal)
        split.addWidget(sidebar)
        split.addWidget(self.tabs)
        split.setHandleWidth(1)
        split.setChildrenCollapsible(False)
        split.setStretchFactor(0, 0)
        split.setStretchFactor(1, 1)
        split.setSizes([250, 1030])
        self.setCentralWidget(split)

        # ---- menus
        menubar = self.menuBar()
        menu_file = menubar.addMenu(tr("file_menu"))
        act_open = QAction(tr("open_dir"), self)
        act_open.setShortcut(QKeySequence.Open)
        act_open.triggered.connect(self.open_dir)
        menu_file.addAction(act_open)
        menu_file.addSeparator()
        act_quit = QAction(tr("quit"), self)
        act_quit.setShortcut(QKeySequence.Quit)
        act_quit.triggered.connect(self.close)
        menu_file.addAction(act_quit)

        menu_help = menubar.addMenu(tr("help_menu"))
        act_about = QAction(tr("about"), self)
        act_about.triggered.connect(self.show_about)
        menu_help.addAction(act_about)

    # ---------------- file list
    def open_dir(self):
        folder = QFileDialog.getExistingDirectory(
            self, tr("select_dir"), str(Path.home()))
        if folder:
            self.scan_folder(folder)

    def add_file(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, tr("select_files"), str(Path.home()), tr("video_filter"))
        for path in files:
            item = QListWidgetItem(Path(path).name)
            item.setData(Qt.UserRole, path)
            self.file_list.addItem(item)
        self.statusBar().showMessage(
            tr("added", n=len(files), total=self.file_list.count()))

    def remove_selected(self):
        for item in self.file_list.selectedItems():
            self.file_list.takeItem(self.file_list.row(item))
        self.statusBar().showMessage(tr("remaining", n=self.file_list.count()))

    def scan_folder(self, folder):
        self.file_list.clear()
        found = []
        for root, _dirs, names in os.walk(folder):
            for name in names:
                if Path(name).suffix.lower() in VIDEO_EXTS:
                    found.append(str(Path(root) / name))
        for path in sorted(found):
            item = QListWidgetItem(Path(path).name)
            item.setData(Qt.UserRole, path)
            self.file_list.addItem(item)
        self.statusBar().showMessage(tr("scanned", n=self.file_list.count()))

    # ---------------- playback wiring
    def _on_double_click(self, item):
        path = item.data(Qt.UserRole)
        if self.tabs.currentIndex() == 0:
            self.single.load(path)
        else:
            self.cmp_front.load(path)
            self.cmp_rear.load(path)
            self.cmp_front.set_track_silent(0)
            self.cmp_rear.set_track_silent(1)

    def _sync_play(self):
        playing = self.cmp_front.is_playing() or self.cmp_rear.is_playing()
        if playing:
            self.cmp_front.pause()
            self.cmp_rear.pause()
        else:
            self.cmp_front.play()
            self.cmp_rear.play()

    def show_about(self):
        QMessageBox.about(
            self, tr("about"),
            tr("about_text", name=tr("app_title"), ver=APP_VER))

    def closeEvent(self, event):
        for panel in (self.single, self.cmp_front, self.cmp_rear):
            try:
                panel.stop()
            except Exception:
                pass
        super().closeEvent(event)


# --------------------------------------------------------------------------
# Stylesheet — macOS-like dark theme
# --------------------------------------------------------------------------
QSS = """
QMainWindow, QWidget { background:#1b1b1e; color:#ffffff; }
QListWidget {
    background:rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.08);
    border-radius:12px; padding:6px; outline:none;
}
QListWidget::item { padding:9px 10px; border-radius:9px; }
QListWidget::item:selected { background:#0a84ff; color:#ffffff; }
QListWidget::item:hover { background:rgba(255,255,255,0.07); }

QPushButton {
    background:rgba(255,255,255,0.08);
    border:1px solid rgba(255,255,255,0.10);
    border-radius:11px; padding:7px 14px; color:#ffffff;
}
QPushButton:hover { background:rgba(255,255,255,0.15); }
QPushButton:pressed { background:rgba(255,255,255,0.05); }
QPushButton#primaryBtn {
    background:#0a84ff; border:1px solid rgba(120,190,255,0.35);
    font-weight:600; border-radius:11px;
}
QPushButton#primaryBtn:hover { background:#1a94ff; }
QPushButton#circleBtn { border-radius:21px; padding:0; }
QPushButton#iconBtn { border-radius:15px; padding:0; font-size:13px; }
QPushButton#syncBtn {
    background:#30d158; color:#ffffff; font-weight:600; border-radius:11px;
}
QPushButton#syncBtn:hover { background:#3ee066; }

QPushButton#segLeft {
    border-top-left-radius:11px; border-bottom-left-radius:11px;
    border-top-right-radius:0; border-bottom-right-radius:0;
    border-right:none; padding:5px 0;
}
QPushButton#segRight {
    border-top-right-radius:11px; border-bottom-right-radius:11px;
    border-top-left-radius:0; border-bottom-left-radius:0;
    padding:5px 0;
}
QPushButton#segLeft:checked, QPushButton#segRight:checked {
    background:#0a84ff; border-color:#0a84ff;
}

QTabWidget::pane {
    border:1px solid rgba(255,255,255,0.07);
    border-radius:12px; top:-1px; background:#141416;
}
QTabBar::tab {
    background:rgba(255,255,255,0.06);
    border:1px solid rgba(255,255,255,0.07); border-bottom:none;
    padding:8px 26px; color:rgba(255,255,255,0.55);
    border-top-left-radius:12px; border-top-right-radius:12px;
}
QTabBar::tab:selected { background:#141416; color:#ffffff; }

QSlider::groove:horizontal {
    height:5px; background:rgba(255,255,255,0.14); border-radius:2px;
}
QSlider::sub-page:horizontal {
    background:rgba(10,132,255,0.85); border-radius:2px;
}
QSlider::handle:horizontal {
    background:#ffffff; width:13px; height:13px; margin:-4px 0; border-radius:7px;
}

QMenuBar { background:#1b1b1e; }
QMenuBar::item:selected { background:rgba(255,255,255,0.1); border-radius:8px; }
QMenu {
    background:#252528; border:1px solid rgba(255,255,255,0.1);
    border-radius:10px; padding:6px;
}
QMenu::item:selected { background:#0a84ff; border-radius:8px; }
QStatusBar { background:#1b1b1e; color:rgba(255,255,255,0.45); }
QLabel { color:rgba(255,255,255,0.72); }
QLabel#caption { font-size:12px; padding:2px 10px; color:rgba(255,255,255,0.55); }
QSplitter::handle { background:transparent; }
"""


def main():
    os.environ.setdefault("QT_FFMPEG_DECODING_HW_DEVICE_TYPES", "videotoolbox")

    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setOrganizationName(ORG_NAME)

    global LANG
    LANG = detect_lang()

    icon_file = resource_path("AppIcon.icns")
    if os.path.exists(icon_file):
        app.setWindowIcon(QIcon(icon_file))

    app.setStyleSheet(QSS)

    window = MainWindow()
    window.show()

    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if args and Path(args[-1]).suffix.lower() in VIDEO_EXTS:
        window.single.load(args[-1])

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
