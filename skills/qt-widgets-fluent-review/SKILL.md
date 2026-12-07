---
name: qt-widgets-fluent-review
description: Independently review, re-review and test completed Qt Widgets/C++ desktop interfaces for Dot against Microsoft Fluent Design, WinUI 3 and Qt guidance. Use when asked for visual, interaction, motion, layout, accessibility, performance or regression acceptance after implementation.
---
# Qt Widgets / C++ Fluent 独立审查与验收

版本 `0.2.1`。供 Dot 在界面完成后按请求发起独立审查、复查或测试。日常设计和开发可自行选择流程。审查默认只读，产品整改按明确授权执行。混合项目按技术栈分别审查并出具结论，共用证据时保留各自的用例和范围。

## 审查流程

1. 读项目约定，确认构建 ID、Qt / 目标 OS、交付范围、运行入口、输入设备、已知缺陷与基准。Qt 5 或特定 Qt 6 小版本以目标文档和 kit 为准。工业场景使用隔离模拟数据和设备替身。
2. 以 [设计基线](references/design-baseline.md) 建立页面、状态、用例与证据矩阵，结合 [Qt Widgets / C++ 专属规则](references/stack-review.md) 审查实现。按 [来源与规则映射](references/sources.md) 查对适用的微软 Fluent / WinUI 3 与 Qt 官方条目，额外适用条目写入 `additional_checks`。
3. 使用项目实际命令构建和运行，记录命令、退出码、警告、环境和日志。在目标图形会话逐图审阅，执行矩阵中的交互、布局、视觉、动效、性能和回归检查。按 D19 验证 Windows 触控；真机或 Windows 系统级触控模拟均可作为通过证据。键盘及可访问性语义是默认检查，屏幕阅读器实测按项目范围单独记录。
4. 按影响严重度记录规则 ID、页面/控件或代码位置、环境、步骤、期望/实际、证据和整改建议。复查时关联原问题，使用新构建重跑失败项及受影响的通过项，记录关闭理由或剩余阻塞。
5. 使用 [报告模板](assets/report-template.json) 与 [报告校验脚本](scripts/validate_report.py) 交付。按下文填写，并逐项复核矩阵和原始证据。

## 报告与签收

- 把模板复制到证据目录，为当前构建填写项目、Qt、环境、范围、审查人和矩阵摘要。记录真实的 `build_exit_code`，以相对于报告目录的 `build_log`、`matrix_results` 指向非空的构建日志和逐例矩阵。逐项填写 `checks`，用 `additional_checks` 列出基线外适用的官方规则，每条使用唯一的 `EXT-…` ID（例如 `EXT-WINDOW-01`）、`title` 和 `source`（官方 URL）。没有额外条目时保留空列表。
- 每个检查填 `PASS`、`FAIL`、`BLOCKED`、`NOT_RUN` 或 `NOT_APPLICABLE`。只有实际结果符合预期且有非空证据文件才填 `PASS`。真实缺陷用 `FAIL`，缺环境或权限用 `BLOCKED`，尚未执行用 `NOT_RUN`，确认范围排除且说明理由才用 `NOT_APPLICABLE`。`W01`、`D20`、`D21` 均为签收必查。证据复核完成后设置 `evidence_reviewed`。待解决的范围内问题写入 `open_issues`。
- 使用 Python 3.9+ 运行 `python <skill目录>/scripts/validate_report.py <report.json>`。成功构建、必需用例实跑通过、适用检查有证据并通过、范围内缺陷已关闭、证据内容已经审阅且报告校验成功时才能签收，否则按实际报告未通过、部分验证或阻塞。脚本校验报告的结构、状态和文件引用，界面质量、证据真实性及范围适用性仍由审查人判断。
- 旧版未标注 schema 的报告可用同一命令追加 `--legacy` 检查原有字段和证据。旧报告须按新模板补齐本次所需实测与复核证据后，才能进入当前版本的验收。
