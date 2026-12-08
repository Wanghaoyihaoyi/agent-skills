---
name: test-audit
description: "有效测试与行为验收。用于编写、修改、审查或清理测试，以及修复回归与业务行为验收；按风险判断是否新增测试，建立独立预期和可复核证据。低风险文案允许零新增测试，不自动扩成全仓治理。"
---

# Test Audit

执行本 skill 时，在开始测试或行为验收前，先发送一条以 `🧪` 开头的简短进度消息，例如：`🧪 开始核对业务预期与验证边界。` 显式调用和自动选用都适用；不要只在最终回复中显示。仅创建、编辑或解释本 skill，不代表执行测试审查。

目标是用与风险相称、能够复核的证据确认业务行为。每项检查都要能说明：保护哪条规则、能发现什么错误、实际验证到哪一层。沿用当前任务的权限；修复任务完成实现与验证，只读审查不修改业务代码，保留他人改动和暂存状态。

先判断是否需要新增测试。需要编写或修改测试时使用 Authoring gate；审查已有测试时使用 下方审查现有测试入口。只有用户明确要求清理整个子系统测试面时才读 [CAMPAIGN.md](CAMPAIGN.md)，不因一次验收启动清理。

## 开始前：预期、边界与停止条件

按风险确定以下三项；复杂验收简短说明，小改可直接体现在检查与结果中，不另设计划关卡：

- **行为与依据**：什么输入或事件应产生什么可观察结果，依据来自哪条用户要求或已确认合同。
- **风险与边界**：可能错在哪一层，哪些依赖真实运行，哪些被替代。
- **验证与停止**：最小充分的检查组合是什么，何时证据已足够。

范围从当前需求、明确故障、本次改动及直接依赖开始。复用已有测试、夹具、隔离环境和工具；只有具体证据缺口才引入依赖，不强制安装 Testcontainers、属性测试框架或 Playwright MCP。纯文案、注释及无行为影响的小改动允许直接检查、局部预览或已有检查，允许零新增测试；保留项目必要的构建、契约和 CI 门禁。

以明确要求和已确认业务合同确定预期，核对需求、日志、调用方、历史测试与当前实现。重要期待值不能取自被测生产函数或同一算法的复制品。预期不明时只能记录当前行为并注明“仅保护行为不变”；关键语义冲突无法自行解决时再追问，继续其他独立工作。

## 选择验证边界

| 风险所在 | 最小有效边界 |
| --- | --- |
| 计算、校验、状态转换 | 稳定函数、模块接口或事件入口的确定性测试。公共 API 不限于 HTTP；复杂内部算法可直接单测。 |
| 数据库、缓存、队列、事务、跨服务序列化 | 真正经过相关依赖的隔离集成测试；存储与恢复问题不能由内存替身证明。 |
| 重复、乱序、取消、重连 | 用受控事件、时钟或调度重现；串行重放不能代替真实并发语义验证。 |
| 页面关键流程 | 核对用户实际得到的页面结果，保留可重复步骤与断言。 |
| 真实模型选择、原生设备、音频与硬件 | 取得相应模型或设备证据；缺条件时完成可执行部分并标明缺口。 |

关键交互保留真实实现。可以替代昂贵外部服务、时钟、超时或难触发错误，但说明替代内容；不能把目标缺陷所在组件模拟成成功，也不绑定私有拆分或无关调用顺序。

断言业务状态与输出、正确的对象和身份、持久化与权限效果、必要副作用及禁止行为。非空、无异常、HTTP 202、工具被调用或日志成功只证明各自事实。仅当次数或顺序是合同的一部分时才断言交互细节，例如禁止重复扣款、确认后才能执行。

等待明确状态或事件并设置合理超时；不固定长等待、不重复直到变绿。隔离数据与身份，保留随机失败输入或种子。测试断言保持简单，不用条件分支跳过核心断言，不吞异常、不写永真断言。测试失败先核对独立业务预期，只有证据证明测试过时或错误才修改并说明依据；不得为通过而删断言、放宽容差或无依据跳过。

## Authoring gate

Choose tests using these criteria; do not require a separate questionnaire:

1. What observable behavior, invariant, or independent contract does it protect?
2. What credible regression makes it fail?
3. Why does existing coverage not already catch that failure? Each contract has
   one primary test owner at the strongest boundary; another layer needs its
   own distinct risk, such as a transport or lifecycle failure the owner cannot
   reach. Prefer extending a table-driven case or shared fixture when clearer; do not
   turn a small regression into unrelated fixture cleanup.
4. Does it need a production seam (export, flag, wrapper, injection hook) that no
   production caller needs? Prefer the real boundary; retain a narrow seam when it is necessary to
   control a credible failure and its cost is justified.

Use the relevant [junk patterns](references/test-review-and-retirement.md#junk-patterns) to challenge the test; keep it
when the [retention bar](references/test-review-and-retirement.md#retention-bar) names an independent contract. A test
that breaks under behavior-preserving refactoring is suspect, not automatically
invalid: public names, bytes, packaging and architecture may be the contract.
Otherwise move assertions to observable behavior at the owning boundary.

## 修复前后对照

优先在改实现前通过真实处理入口建立最小回归：同一测试在旧实现上因目标业务错误失败，修复后通过。再补充或复用直接受影响的合法行为，防止靠屏蔽所有结果消除错误。缺依赖、导入失败、服务未启动或测试自身出错都不算复现。

若交付声称支持一类行为，在已有用例上选一个真实变式，尽量只改变不该影响结果的因素（如界面布局或指令措辞），核对实际目标和结果；有误触风险时补查一个该拒绝的条件。只验原例就只报告原例，不能宣称整类通过。局部需求无需凑变式。

代码已改好时，在安全的隔离副本中对照修复前后，保护用户未提交修改；无法核对时明确写“未验证修复前失败”。偶发问题优先利用已捕获轨迹、受控时钟、事件顺序或并发屏障；有限次未复现只说明这些运行中未观察到问题。

## 按需读取专项验收

异步任务、语音、模型或设备验收，以及现有证据确有缺口而需要变异、属性、差分、契约或故障恢复验证时，读取 [专项行为验收](references/behavior-acceptance.md) 的对应部分。确定性回归已经充分时，不追加同义的高级测试；不向生产或共享工作区注入错误，不为对照重复真实扣费、发送或写入。

## CI 稳定性与运行成本

CI 偶发失败和耗时排查由 [hunt 的 CI 指引](../hunt/references/ci-maintenance.md) 承接运行历史、根因与收益分析；本 skill 负责检查修复后的测试是否仍保护真实行为。慢或偶发失败都不是删除测试的依据，不把重跑变绿当成修复；只有已证明无效或被更强证明替代的测试才进入删除审查。

## 审查现有测试（按需）

只有要评估、改写或删除现有测试时，查阅[测试价值与退役](references/test-review-and-retirement.md)的相关部分。普通修复或验收不启动清理；交付只需说明行为、实际检查、结果及未覆盖项。
