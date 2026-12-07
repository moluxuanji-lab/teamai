# Qt Quick / QML 专属审查
| ID | 检查点 | 验证 |
|---|---|---|
| Q01 | 确认 Qt、Quick Controls、CMake、QML 模块版本；不要无验证使用新 API | 目标 kit 配置与构建 |
| Q02 | RowLayout/ColumnLayout/GridLayout、Layout.*、implicitWidth/Height 合理；避免同一布局方向同时绑定几何与 anchors | 源码、缩放、长文本 |
| Q03 | 统一主题单例/令牌、Palette、状态和控件模板；不强制 FluentWinUI3 或第三方依赖 | 主题切换、源码 |
| Q04 | 优先具备语义的 Controls；自绘控件补齐键盘、焦点、Accessible 名称/角色/状态及禁用逻辑 | Quick Test、QML Accessible 或平台无障碍树（不运行读屏） |
| Q05 | 状态/Transition/Behavior 与交互一致；动画取消后恢复正确值，快速切换不积压 | 动态录像、自动断言 |
| Q06 | QML/C++ 责任分离，属性绑定、NOTIFY、model 更新与对象生命周期正确；无绑定循环、undefined、无效连接 | qmllint、运行日志、代码审查 |
| Q07 | ListView/TableView delegate 复用与按需加载适当，避免大量隐藏 Item 和重型 binding；后台工作不阻塞 GUI | 大数据、QML Profiler |
| Q08 | Popup/Drawer/Dialog 的层级、遮罩、焦点恢复、Esc、边界与定位 | 键盘和多尺寸实跑 |
| Q09 | SVG/图标/字体与 DPR 合理；必要时关闭昂贵模糊/阴影，动画降级 | 高 DPI、不同渲染后端（适用） |
| Q10 | 数据模型、业务状态与页面生命周期解耦；离开/返回页面不丢关键状态，异步完成不更新已销毁对象 | 模拟断线、页面切换与回归 |

## 执行建议
使用项目原有构建预设。核实真实目标后运行 `cmake --preset <preset>`、`cmake --build --preset <build-preset>`（仅项目确有预设时）；否则沿用工程命令。使用该 kit 的 qmllint，确保 QML import 路径正确；如 CMake 提供 lint 目标，可执行 `cmake --build <build-dir> --target <实际lint目标>`。不得假设所有项目存在同名目标。Qt Quick Test 使用项目注册的测试及 `ctest --test-dir <build-dir> --output-on-failure`（多配置追加 `-C <config>`），在真实图形会话验证输入、渲染及窗口行为。可使用 TestCase 的 verify/compare/tryCompare 和键鼠模拟；断言有意义结果，不能只测试对象存在。若没有测试框架，在允许改动范围内添加测试，否则标记缺口。用目标 Qt 版本支持的 TestCase.touchEvent 补测点按、滑动和取消；系统软键盘时序、焦点回归及窗口遮挡仍按 D19 在真机上验证。通过 QML Profiler 定位热点；检查 release 构建。不要把 headless 截图当成 Windows 原生窗口验证。
