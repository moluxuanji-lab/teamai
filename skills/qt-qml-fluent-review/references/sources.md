# 来源与规则映射

微软 Fluent / WinUI 3、Windows 平台指南和 Qt 官方文档作为判定依据。第三方 Skills 用于补充审查启发，按 [设计基线](design-baseline.md) 转换为 Qt 可观察结果。记录实际采用的条目、版本或提交、适用范围和证据。项目自定的数值、主题和策略应写明理由。

## Microsoft Fluent、WinUI 3 和无障碍

- 视觉、控件、主题及一致性（D01–D07、D18、D20）。[Fluent 2](https://fluent2.microsoft.design/) · [Windows Design](https://learn.microsoft.com/en-us/windows/apps/design/) · [WinUI 3](https://learn.microsoft.com/en-us/windows/apps/winui/winui3/) · [WinUI Gallery](https://github.com/microsoft/WinUI-Gallery) · [Windows 材质](https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/materials)
- 内容、窗口和自适应（D02、D09、D10、D14、D16）。Qt 断点按产品任务和实际可用工作区确定。[内容与间距](https://learn.microsoft.com/en-us/windows/apps/design/basics/content-basics) · [屏幕尺寸与断点](https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design) · [业务应用设计](https://learn.microsoft.com/en-us/windows/apps/get-started/line-of-business/design-for-lob) · [Windows 最佳实践](https://learn.microsoft.com/en-us/windows/apps/get-started/best-practices)
- 动效目的和 Windows 动画偏好（D08、D17）。平台偏好方案按产品的 Windows 集成方式确认。[Windows Motion](https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/motion) · [Windows UISettings.AnimationsEnabled](https://learn.microsoft.com/en-us/uwp/api/windows.ui.viewmanagement.uisettings.animationsenabled)
- 输入、无障碍语义、对比和触控（D04–D06、D11、D12、D19）。WCAG 用于对应对比度和可达性参考。[Windows Accessibility](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/accessibility-overview) · [高对比主题](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/high-contrast-themes) · [触控交互](https://learn.microsoft.com/en-us/windows/apps/develop/input/touch-interactions) · [触控目标](https://learn.microsoft.com/en-us/windows/apps/develop/input/guidelines-for-targeting) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- 微软的 WinUI 审查方法可作为证据流程参考，Qt 执行使用自己的技术栈工具（D20、D21）。[winui-design](https://github.com/microsoft/winappCli/blob/main/plugins/winui/agent-plugin/skills/winui-design/SKILL.md) · [winui-code-review](https://github.com/microsoft/winappCli/blob/main/plugins/winui/agent-plugin/skills/winui-code-review/SKILL.md) · [winui-ui-testing](https://github.com/microsoft/winappCli/blob/main/plugins/winui/agent-plugin/skills/winui-ui-testing/SKILL.md)

## Qt 官方工程资料

- Qt 通用构建及实测相关。[High DPI](https://doc.qt.io/qt-6/highdpi.html) · [Accessibility](https://doc.qt.io/qt-6/accessible.html) · [Qt Test](https://doc.qt.io/qt-6/qttest-index.html) · [Animation Framework](https://doc.qt.io/qt-6/animation-overview.html)
- 布局、样式和语义。[Qt Quick Layouts](https://doc.qt.io/qt-6/qtquicklayouts-overview.html) · [FluentWinUI3 Style](https://doc.qt.io/qt-6/qtquickcontrols-fluentwinui3.html) · [Qt Quick Accessibility](https://doc.qt.io/qt-6/accessible-qtquick.html)
- Qt Quick 动画、分析和自动化。[Animator](https://doc.qt.io/qt-6/qml-qtquick-animator.html) · [Performance](https://doc.qt.io/qt-6/qtquick-performance.html) · [QML Profiler](https://doc.qt.io/qt-6/qtquick-profiling.html) · [qmllint](https://doc.qt.io/qt-6/qtqml-tooling-qmllint.html) · [Qt Quick Test](https://doc.qt.io/qt-6/qtquicktest-index.html) · [TestCase.touchEvent](https://doc.qt.io/qt-6/qml-qttest-testcase.html#touchEvent-method)

## 第三方 Skills 的 Qt 适配

| 来源 | 采用的思想与对应规则 | 资料 |
|---|---|---|
| UI UX Pro Max | 优先排查对比、焦点、无悬停依赖、加载反馈、可用工作区和一致性（D02、D05、D10–D13、D18）。使用 Qt 可访问性和 Windows 触控尺度。 | [Skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/ad81b313fe9708039bde40a286605540bab736e9/.claude/skills/ui-ux-pro-max/SKILL.md) · [Quick Reference](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/ad81b313fe9708039bde40a286605540bab736e9/.claude/skills/ui-ux-pro-max/references/quick-reference.md) |
| Taste Skill | 检查明确的视觉层级、克制的装饰、稳定的控件占位、即时焦点与减少动画下的最终画面（D02、D05、D08、D10、D18、D20）。取舍以桌面专业工具和 Fluent 语义为准。 | [Skill](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md) · [Motion](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/references/motion.md) · [Gate](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/references/gate.md) |
| Impeccable | 把视觉对照、代码定位、可访问性、边界输入、失败恢复及真实与模拟证据的区别落到每项结论（D10–D13、D17、D19–D21）。 | [Audit](https://github.com/pbakaus/impeccable/blob/d3c30a3d8602da7fb25bf684c211577174296b92/.agents/skills/impeccable/reference/audit.md) · [Adapt](https://github.com/pbakaus/impeccable/blob/d3c30a3d8602da7fb25bf684c211577174296b92/.agents/skills/impeccable/reference/adapt.md) · [Harden](https://github.com/pbakaus/impeccable/blob/d3c30a3d8602da7fb25bf684c211577174296b92/.agents/skills/impeccable/reference/harden.md) |
| Emil Kowalski Skills | 用触发频率、动效意义、空间起点、缓动、可中断性和帧预算审查动画，根据目标 Qt 渲染和事件机制实际测量（D08、D17、Q05 / W05）。 | [Review Animations](https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/review-animations/SKILL.md) · [Animation Performance](https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/animation-performance/SKILL.md) |

上游的 CSS、React、Web 指标、移动端阈值和营销式视觉只适用于其原场景。在 Qt 用对应的控件语义、逻辑坐标、工作区、实测帧时间和 Qt 工程工具。第三方项目用于对照具体控件，记录版本、参考点和实际差异。拟引入依赖或资源时核查许可证及商用和分发条件、API、支持范围、可访问性和性能。

## 补充视觉样例

- Windows 实际应用和 Qt Quick 控件。[Microsoft PowerToys](https://github.com/microsoft/PowerToys) · [FluentUI](https://github.com/zhuzichu520/FluentUI) · [QWinui3](https://github.com/wuyijing-dev/QWinui3)
