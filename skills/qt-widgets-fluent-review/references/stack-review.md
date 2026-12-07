# Qt Widgets / C++ 专属审查

结合 [设计基线](design-baseline.md) 实跑。下列检查聚焦 Widgets 实现和专属风险。

| ID | 检查点 | 验证 |
|---|---|---|
| W01 | 核对 Qt、编译器、CMake/qmake、目标系统和部署插件版本，当前 kit 实际拥有使用的 API 和依赖 | 目标 kit 构建、运行及插件加载日志 |
| W02 | 审查 QLayout、QSizePolicy、sizeHint、minimumSizeHint、stretch 和滚动容器。避免无依据的固定几何，确认长文本、大字体和临界宽度收缩时主操作仍可达 | 多尺寸、字体放大、伪本地化、连续缩放 |
| W03 | 使用 QPalette、QStyle/QProxyStyle 或集中样式令牌。检查 QSS 或自绘覆盖是否保留主题、高对比、禁用和焦点等状态 | 切换系统主题，核对控件状态与回退 |
| W04 | 核对 QPainter 自绘控件的键鼠语义、Tab 顺序、focusPolicy、accessibleName 及必要的 QAccessible 接口 | Qt Test、QAccessible 或平台无障碍树 |
| W05 | 检查 QPropertyAnimation / QVariantAnimation 的所有权、取消与重入。优先局部反馈，验证动画属性是否触发父级布局或全窗重绘 | 快速反向、关闭弹层、减少动画、帧时间及最终状态断言 |
| W06 | 核对 QObject 生命周期、信号槽、线程归属、跨线程传递和异步任务取消。GUI 更新留在 GUI 线程，窗口关闭时释放工作和回调 | 构建、负载跟踪、窗口关闭、过期回调与重入测试 |
| W07 | 核对 QAbstractItemModel / QTableView / QTreeView 的模型通知、选中与编辑状态。大数据优先使用 delegate，逐格 QWidget 须有测量依据 | 大数据滚动、增删、排序筛选、选择留存及模型一致性 |
| W08 | 检查菜单、对话框与工具提示的定位、模态和关闭方式。退出后恢复合适焦点，避免遮挡当前字段和主要按钮 | 键盘、多屏、紧凑尺寸和软键盘实测 |
| W09 | 核对高 DPI 图标、QPixmap DPR、QFontMetrics 和逻辑坐标。自绘热区与画面吻合，避免重复缩放与高频创建缓存 | 实际系统缩放、跨屏、像素与命中验证 |
| W10 | 自定义标题栏保留 Windows 窗口缩放、拖动、最大化、还原、系统菜单及适用的贴靠。记录替代方式及覆盖 | Windows 实机或交互式 VM |

## 执行建议

- 沿用实际 CMake preset、构建目录或工程的 qmake 入口。用项目已有 Qt Test 和测试注册运行，适用时使用 `ctest --test-dir <build-dir> --output-on-failure`，多配置构建追加 `-C <config>`。记录实际收集到的测试数，零用例表示覆盖缺口。
- 用 QTest 键鼠输入、QSignalSpy 和 QTRY_* 断言最终状态、命令次数及异步恢复。按 Qt 版本选用 QAbstractItemModelTester 与 QTest::touchEvent，分别捕捉模型一致性与触摸逻辑回归。系统软键盘与触摸体验按 D19 在真机或 Windows 系统级模拟中实测。
- 用项目已有 profiler 或 QElapsedTimer 测量事件循环延迟、布局与绘制成本，包含大表格更新和持续数据输入。目标发布配置复测，记录样式、Qt kit、数据量和负载。离屏测试与 Windows 桌面交互分别记录。
