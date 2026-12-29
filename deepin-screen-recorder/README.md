# deepin-screen-recorder packaging notes

Upstream: https://github.com/linuxdeepin/deepin-screen-recorder  
Source used by this spec: direct linuxdeepin upstream (6.7.4)  
Spec: `deepin-screen-recorder.spec`

## 补丁说明 / Patches

### Patch0: [`01-use-qt-host-tools.patch`](01-use-qt-host-tools.patch)

顶层 qmake 工程通过 `$$[QT_HOST_BINS]` 定位 `lupdate` 和 `lrelease`，
避免按固定路径找不到 Fedora 的 Qt 6 工具。只保留 `release_translations`，
构建时将已有翻译编译为 `.qm`，不改写上游 `.ts` 文件。

Upstream hard-codes `/usr/lib/qt6/bin/lupdate` and `lrelease` and enables
`update_translations`. The top-level qmake project now uses
`$$[QT_HOST_BINS]` and keeps only `release_translations`, compiling
shipped `.ts` files to `.qm` without rewriting the translations.

### Patch1: [`03-use-system-libs.patch`](03-use-system-libs.patch)

在 `src.pro` 中通过 pkg-config 引入 FFmpeg、PortAudio、libv4l2、libudev 和 OpenCV 4，
去掉对 `opencv_small` 的依赖，并通过 Qt 宿主工具目录定位 `lrelease`。
显式定义 `OCR_SCROLL_FLAGE_ON`，确保 Treeland 截图代码引用的 OCR 和滚动截图类参与构建。

Fedora does not provide the Debian `opencv_small` bundle. The patch links
FFmpeg, PortAudio, libv4l2, OpenCV 4 and libudev through pkg-config in
`src.pro` and uses Qt's host `lrelease`. Defining `OCR_SCROLL_FLAGE_ON`
ensures the OCR and scrolling classes referenced by Treeland capture
code are built.

### Patch2: [`04-fix-desktop-entry.patch`](04-fix-desktop-entry.patch)

将启动器中的 `NotShowIn=DeepinTablet` 改成 `NotShowIn=X-DeepinTablet;`，
为自定义桌面名称添加 `X-` 前缀并补齐列表分号，使桌面文件能通过格式检查。

The desktop entry now uses `NotShowIn=X-DeepinTablet;`. The `X-` prefix
marks a custom desktop name and the semicolon terminates the list,
fixing desktop-entry validation.

### Patch3: [`05-drop-x86-multiarch-includes.patch`](05-drop-x86-multiarch-includes.patch)

移除主程序和单元测试中写死的 Debian x86_64 QtWidgets、GLib 头文件路径，
避免 Fedora 构建引用不存在的目录，尤其避免 aarch64 构建混入 x86_64 路径。

The source unconditionally added the Debian x86_64 Qt include path, and the
unit-test project added an x86_64 glib path. Neither exists on Fedora and
neither belongs in an architecture-neutral build. The patch removes both.

### Patch4: [`06-backport-repair-treeland-recording-session-lifecycle.patch`](06-backport-repair-treeland-recording-session-lifecycle.patch)

上游提交 [`05be16b`](https://github.com/linuxdeepin/deepin-screen-recorder/commit/05be16b) 的回移（6.7.4 之后，尚未发布）。
截图常驻进程空闲时一直占用 `com.deepin.ScreenRecorder`，因此在 Treeland 下点击任务栏的“录屏”
无法启动录屏会话，没有任何反应。升级到包含该提交的版本后可删除。

Backport of upstream commit
[`05be16b`](https://github.com/linuxdeepin/deepin-screen-recorder/commit/05be16b),
which is newer than 6.7.4 and not in a release yet. The idle screenshot
daemon kept owning `com.deepin.ScreenRecorder`, so on Treeland the Record
entry of the dock could not activate a recording session and did nothing.
Drop it when updating to a release that has the commit.

### Patch5: [`07-record-fall-back-when-ffmpeg-has-no-libx264.patch`](07-record-fall-back-when-ffmpeg-has-no-libx264.patch)

Treeland 录屏固定使用 `-c:v libx264`，而 Fedora 的 `ffmpeg-free` 没有该编码器，
录屏一开始 FFmpeg 就以 `Unknown encoder 'libx264'` 退出，不生成文件。
补丁在没有 libx264 时依次尝试 libopenh264 和内置的 mpeg4，选用第一个能按实际帧尺寸编码的编码器；
有 libx264 时行为不变。

The Treeland recorder always passes `-c:v libx264` to FFmpeg. Fedora's
`ffmpeg-free` has no such encoder and exits with `Unknown encoder
'libx264'` as soon as a recording starts, so no file is written. When
libx264 is missing, the patch tries libopenh264 and then the built-in
mpeg4 encoder, and uses the first one that encodes a frame of the real
size. With libx264 nothing changes. Not upstream yet.

### Patch6: [`08-recordtime-stop-over-dbus-even-on-wayland.patch`](08-recordtime-stop-over-dbus-even-on-wayland.patch)

在 aarch64、loongarch、mips 和 sw_64 上，任务栏计时器在 Wayland 会话中只写 `stopRecord.txt`，
不调用 D-Bus 的 `stopRecord`。计时器运行在 `trayplugin-loader` 中，该进程没有
`DDE_CURRENT_COMPOSITOR`，于是把 Treeland 当成普通 Wayland，点击计时器无法停止录屏。
补丁保留写文件，同时总是发送 D-Bus 请求。

On aarch64, loongarch, mips and sw_64 the dock timer stops a recording
in a Wayland session by writing `stopRecord.txt` and skips the D-Bus
`stopRecord` call. The widget runs inside `trayplugin-loader`, which is
started without `DDE_CURRENT_COMPOSITOR`, so a Treeland session is taken
for plain Wayland and clicking the timer does not stop the recording.
The patch keeps the file and always sends the D-Bus request too. Not
upstream yet.

### Patch7: [`09-utils-treat-every-qt6-build-as-v23.patch`](09-utils-treat-every-qt6-build-as-v23.patch)

`isSysGreatEqualV23()` 在非 Deepin 发行版上返回 false，`AudioUtils` 因而不会连接
`org.deepin.dde.Audio1`，系统音频被视为不可用，“麦克风和系统音频”的录屏只有麦克风。
Qt 6 构建中 V20 的实现本来就不参与编译，补丁让 Qt 6 构建直接返回 true。

`isSysGreatEqualV23()` answers false unless the system is Deepin, so on
Fedora `AudioUtils` never connects to `org.deepin.dde.Audio1`, the system
audio is reported as unavailable, and a recording set to "microphone and
system audio" has the microphone only. The V20 code is already compiled
out of Qt 6 builds, so the patch returns true there. Not upstream yet.

## Build notes

The package uses qmake6 and Fedora's system FFmpeg/OpenCV/GStreamer stack.

The "识别文字" action delegates to the `com.deepin.Ocr` D-Bus service
provided by the separately packaged `deepin-ocr`; it does not use UOS AI.
