# 来源与引用策略
核对日期：2026-12-08（公开网页资料，未逐一构建运行）。每次使用时按项目 Qt/OS 版本核对适用性，记录 URL、版本或 commit、规则摘要与证据；链接变化时重新核对，不凭记忆造规范。本文为独立整理，不复制上游实现、不声称微软授权或认证。

## 规范与官方样例（优先）
- Microsoft Windows design: https://learn.microsoft.com/en-us/windows/apps/design/
- 布局与间距: https://learn.microsoft.com/en-us/windows/apps/design/basics/content-basics
- Windows 触控交互: https://learn.microsoft.com/en-us/windows/uwp/input-and-devices/touch-interactions
- Windows 触控目标: https://learn.microsoft.com/en-us/windows/apps/develop/input/guidelines-for-targeting
- 动效: https://learn.microsoft.com/en-us/windows/apps/design/motion/
- Windows 最佳实践: https://learn.microsoft.com/en-us/windows/apps/get-started/best-practices
- LOB 专业软件: https://learn.microsoft.com/en-us/windows/apps/get-started/line-of-business/design-for-lob
- WinUI Gallery: https://github.com/microsoft/WinUI-Gallery
- Microsoft PowerToys（实际应用参考）: https://github.com/microsoft/PowerToys
- Microsoft winui-design: https://github.com/microsoft/win-dev-skills/blob/main/plugins/winui/agent-plugin/skills/winui-design/SKILL.md
- Microsoft winui-code-review: https://github.com/microsoft/winappCli/blob/main/plugins/winui/agent-plugin/skills/winui-code-review/SKILL.md
- Microsoft winui-ui-testing: https://github.com/microsoft/winappCli/blob/main/plugins/winui/agent-plugin/skills/winui-ui-testing/SKILL.md
- WCAG 2.2（对比度检查参考，不宣称桌面软件自动符合 WCAG）: https://www.w3.org/TR/WCAG22/

WinUI 专属 XAML、API、分析器和运行工具不直接移植到 Qt；仅借鉴设计原则、先运行再审查的闭环及证据方法。必要时独立运行 WinUI Gallery 比较，不安装未经允许的依赖，不运行不可信脚本。

## Qt 官方工程资料
- High DPI: https://doc.qt.io/qt-6/highdpi.html
- Accessibility: https://doc.qt.io/qt-6/accessible.html
- Qt Quick Test 触控事件: https://doc.qt.io/qt-6/qml-qttest-testcase.html#touchEvent-method
- Qt Test: https://doc.qt.io/qt-6/qttest-index.html
- QML lint: https://doc.qt.io/qt-6/qtqml-tooling-qmllint.html
- Qt Quick Test: https://doc.qt.io/qt-6/qtquicktest-index.html
- Qt Quick accessibility: https://doc.qt.io/qt-6/accessible-qtquick.html
- QAccessible: https://doc.qt.io/qt-6/qaccessible.html
- Animation framework: https://doc.qt.io/qt-6/animation-overview.html

## 第三方视觉参考（不作为规范，不强制使用）
- Widgets 主参考：ElaWidgetTools https://github.com/Liniyous/ElaWidgetTools
- QML 主参考：FluentUI https://github.com/zhuzichu520/FluentUI
- Widgets 补充：QFluentWidgets https://github.com/zhiyiYo/PyQt-Fluent-Widgets 、Fluent-Qt https://github.com/calvinhxx/Fluent-Qt
- QML 补充：QWinui3 https://github.com/wuyijing-dev/QWinui3
对比对应控件的静态和动态表现，挑选优点并记录具体参考版本；不得因项目受欢迎就判定符合规范。若要引入依赖或拷贝代码/资源，先审查版本、维护状态、许可证（含商用/分发条件）、性能、无障碍、构建和安全，再获得项目所需授权。不得直接移植不同技术栈的代码。
