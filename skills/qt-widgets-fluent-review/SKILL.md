---
name: qt-widgets-fluent-review
description: Design, implement, review and validate Fluent/WinUI 3-style Qt Widgets/C++ desktop interfaces; use for UI modernization, visual QA, responsive layout, themes, accessibility, animation, and regression testing. Trigger for new or revised Qt Widgets/C++ pages and controls. Do not use for native WinUI XAML or the other Qt UI stack alone.
---
# Qt Widgets/C++ Fluent 设计、实现与验收
版本：0.1.1。默认中文报告，代码遵循工程约定。适用于 Qt 6 为主的桌面应用；Qt 5 必须按实际版本核对，不能套用 Qt 6 API。混合工程分别调用两套 Skill，集成测试共享证据但分别判定。

## 强制工作流
1. 识别项目、Qt 版本、技术栈、目标系统、构建入口、权限、改动范围与实际运行能力。读项目规则。审查模式不修改产品代码；实施/整改模式仅在授权范围内改动。没有 GUI 或目标系统时不能冒充实跑。对工业设备使用模拟数据，不发真实控制指令。
2. 阅读 `references/design-baseline.md`、`references/stack-review.md`、`references/sources.md`。列出适用规则、官方来源及版本；覆盖官方推荐的适用条目，包括本地清单尚未列出的建议。官方没有要求的风格决策记录为项目约定。以 WinUI Gallery 为官方视觉基准，优先参照 Liniyous/ElaWidgetTools 的优秀视觉和动效；其他项目用于补充，不强制使用任何组件库（包括 Qt 自带 Fluent/Windows 样式）。选择方案前核对许可、API 和性能，不机械照搬。
3. 先建立页面/控件/状态清单、响应式策略、共享设计令牌、测试矩阵与基准截图；不能截取时记录原因。以真实业务流组织页面，不把每个元素都做成卡片。优先保证任务效率、清晰度、可访问性与一致性。
4. 按授权模式实施或给出可定位的审查发现。所有修改遵循项目架构、保持功能完整，不为视觉效果改坏业务逻辑。用项目真实构建命令编译并运行；检查错误/警告和回归测试；记录命令、退出码、环境和日志，不虚构成功。
5. 必须实跑逐项检查：所有受影响页面的截图及对照、不同窗口尺寸和连续缩放、DPI、深浅色/高对比、交互/动画、键盘与无障碍语义、工业 Windows 触控平板（D19）、性能、业务状态与异常路径。遵循 baseline 矩阵并根据风险补充。逐张审视截图并定位差异；对动效用录像/帧时间，对行为用断言或操作记录。工具不可用则标记 BLOCKED 或 NOT_RUN；真实缺陷为 FAIL。仅确实不适用的项可记 NOT_APPLICABLE 并写理由。
   不执行 Windows Narrator 或其他屏幕阅读器实测；仍检查键盘、焦点及控件可访问名称、角色、状态，不得把语义检查说成已实测读屏。若缺真实触控设备，记录触控阻塞，继续完成软件层及其他检查。
6. 建立问题清单（严重度、规则 ID、位置、复现、期望/实际、证据、修复及回归）。修复授权范围内的缺陷，然后重新构建、重跑失败和受影响的通过项，更新证据；不得为了通过而删除检查、把失败改 N/A 或捏造日志。无法修复则明确阻塞，不循环无效重试。
7. 交付报告：复制 `assets/report-template.json` 到项目证据目录，填入每项状态和证据文件相对路径；保存完整矩阵逐例结果、实际截图/录屏、日志、对照与差异、未关闭问题。运行 `python <skill目录>/scripts/validate_report.py <report.json>`（Python 3.9+）。脚本只检查报告结构与证据文件存在性，不验证内容真实性或界面质量。人工/Agent 还须逐项复核证据与规范适用性；不得把脚本通过等同于视觉合格。

## 完成门槛
所有适用 D 与 W 检查项、额外适用的官方规则均有证据并通过；无未关闭范围内缺陷；真实目标平台的必需测试执行完毕；报告校验通过且证据内容已审查。否则结论只能是未通过/部分验证/阻塞。只有授权人明确批准的范围变化可调整验收范围，必须记录；不能自动宣布 100% 官方合规。没有产品项目时只能交付设计/审查计划，不能宣布产品通过。

## 交付格式
项目与版本、范围及限制；引用规则及版本；设计决策与对照图；逐页截图与测试矩阵；构建和测试日志；缺陷、整改和回归；最终门槛状态。只在最终阶段展示结果给用户（除非用户请求中间截图或需要决策），保留内部原始证据。
