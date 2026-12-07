# Qt Widgets / C++ 专属审查
| ID | 检查点 | 验证 |
|---|---|---|
| W01 | 确认 Qt、编译器、CMake/qmake 及目标系统版本，项目 API 和依赖实际存在 | 目标 kit 构建 |
| W02 | QLayout、QSizePolicy、sizeHint/minimumSizeHint、stretch 合理；不使用无必要固定几何 | 多尺寸、字体、长文本 |
| W03 | 集中 QPalette、QStyle/QProxyStyle、主题令牌，谨慎使用 QSS；不强制 Qt 原生样式或第三方库 | 主题切换、控件全状态 |
| W04 | 自绘 QPainter 控件保留键鼠和辅助技术语义；QAccessible、accessibleName、焦点策略及 Tab 顺序正确 | QTest、QAccessible 或平台无障碍树（不运行读屏） |
| W05 | QPropertyAnimation/QVariantAnimation 生命周期、所有权、取消/重入正确，动画不破坏 layout | 快速输入、录屏、代码审查 |
| W06 | QObject 所有权、信号槽、线程归属正确；后台任务不得直接修改 GUI，事件循环无阻塞 | 构建、日志、负载与取消 |
| W07 | QAbstractItemModel/QTableView/QTreeView 与 delegate 高效，模型通知正确；避免每格创建 QWidget（除非有依据） | 大数据、滚动、更新、筛选 |
| W08 | 菜单、对话框、工具提示、弹层定位及焦点恢复正确，模态合理且可退出 | 键盘、多屏、多尺寸 |
| W09 | 高 DPI 图标、QPixmap DPR、字体度量和逻辑坐标正确；自绘避免手动重复缩放 | 真实系统缩放、跨屏 |
| W10 | 自定义窗口标题栏不破坏系统 resize、拖动、最大化、还原、贴靠与系统菜单；不支持时说明并使用可靠回退 | Windows 实机或交互式 VM |

## 执行建议
沿用项目构建配置及编译器警告设置；CMake 项目按实际 preset 或构建目录执行构建，已有 qmake 项目不强制迁移。用 Qt Test 的 QTest 键鼠输入、QSignalSpy 和 QTRY_* 等验证业务状态，模型适用时考虑 QAbstractItemModelTester，使用前确认当前版本。使用 `ctest --test-dir <build-dir> --output-on-failure`（多配置追加 `-C <config>`）或项目已有测试入口。使用 QTest::touchEvent（按目标 Qt 版本核对 API）可补触控逻辑回归，但不可替代 D19 真机。真实图形会话检查窗口系统行为，性能用项目已有 profiler 或实际计时。离屏测试不能证明 Windows 桌面集成。自绘/QSS 仅在满足语义、稳定性、许可证与实际效果时采用。
