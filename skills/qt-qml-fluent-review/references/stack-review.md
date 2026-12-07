# Qt Quick / QML 专属审查

结合 [设计基线](design-baseline.md) 实跑。下列检查聚焦 Qt Quick 实现和专属风险。

| ID | 检查点 | 验证 |
|---|---|---|
| Q01 | 核对 Qt、Quick Controls、构建 preset、QML 模块和部署 import。按目标 kit 确认 API 与当前样式是否可用 | 目标 kit 构建、运行和导入日志 |
| Q02 | 审查 RowLayout / ColumnLayout / GridLayout、Layout.* 和 implicitWidth / implicitHeight。由布局控制的子项避免绑定相同方向的几何或 anchors。确认临界宽度反复变化时保持选择、滚动位置和输入上下文 | 连续缩放、伪本地化、软键盘及布局警告 |
| Q03 | 审查主题单例、控件 Palette、模板和状态切换。采用 FluentWinUI3 时核对目标 Qt 版本及自绘覆盖是否保留系统主题、高对比和控件状态 | 主题切换、控件状态对照、目标版本构建 |
| Q04 | 优先采用带 Qt Quick 语义的 Controls，自绘项补足 Accessible 名称、角色、状态、动作和焦点。检验禁用或隐藏后输入和焦点行为 | Quick Test、Qt 可访问性接口或平台无障碍树 |
| Q05 | 核对 State、Transition、Behavior 的属性与终态。视觉属性可由合适的 Animator 驱动，依赖逻辑值同步的命中、业务状态或焦点仍要显式验证。减少动画时跳到可操作终态 | 快速反向、取消、切页及减少动画用例，录屏或时间记录与断言 |
| Q06 | 审查 QML / C++ 边界、NOTIFY、绑定变化、model 更新和对象所有权。检查绑定循环、undefined、失效连接及热路径重复求值 | qmllint、运行日志、绑定追踪、场景断言 |
| Q07 | ListView / TableView 虚拟化、delegate 复用及 Loader 按需实例化应符合场景。复用后核对选择、编辑和焦点取自当前 model。后台工作避免阻塞 GUI | 大数据滚动、筛选、插入、模型重置，QML Profiler |
| Q08 | 验证 Popup / Drawer / Dialog 的 overlay、定位、关闭策略和焦点恢复。键盘、触摸及窗口边缘都应可操作 | 键盘、触摸、跨屏和多尺寸实测 |
| Q09 | 用目标 DPR 检查图标、图像与字体。检测 layer、模糊、离屏渲染和 overdraw 的开销，按目标渲染后端检查静态回退 | 高 DPI 截图、渲染后端信息和性能测量 |
| Q10 | 数据模型、业务状态和页面生命周期解耦。返回页面后保留业务需要的状态，忽略已经撤销或过期的异步结果 | 模拟断线、重入、页面卸载和旧请求晚到的回归 |

## 执行建议

- 使用项目已有 CMake preset 或构建命令。用目标 kit 的 `qmllint` 或项目已注册的 lint 目标，配置正确的 QML import 路径。执行项目注册的 Qt Quick Test，适用时用 `ctest --test-dir <build-dir> --output-on-failure`，多配置构建追加 `-C <config>`。记录实际收集到的测试数，零用例表示覆盖缺口。
- 用 TestCase 的 verify、compare、tryCompare 等断言用户可见状态、焦点及业务结果。用目标 Qt 版本的 TestCase.touchEvent 补测手势和取消，实际系统 DPI 在目标 Windows 环境实测；软键盘与触摸体验按 D19 在真机或 Windows 系统级模拟中实测。离屏测试和真实图形会话分别记录。
- 用 QML Profiler 定位创建、绑定、JavaScript、动画或场景图热点。用目标发布配置复测，记录 profiler 是否开启、渲染后端和 Qt kit，保持基准及候选构建条件一致。
