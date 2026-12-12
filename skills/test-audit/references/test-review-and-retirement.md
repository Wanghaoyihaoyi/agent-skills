# Test review and retirement

Use the relevant section to review existing tests. Do not run a subsystem-wide cleanup unless the user requested it. For a scoped file or diff, stop at that boundary.

## Junk patterns

Use these patterns to spot weak tests. Check the independent contract and
remaining coverage before deciding whether to rewrite or remove a test.

- assertion-free coverage probes;
- self-comparisons and identity copiers;
- copied fixtures, inventories, manifests, or export lists;
- exact source, import, or string greps;
- private predicate or call-shape tests duplicated at real boundaries;
- duplicate invocations of the same contract;
- provider-local replays of shared helpers;
- tests whose only purpose is preserving test-only exports, globals, or wrappers;
- dead production code whose only callers are tests;
- expected values produced by the helper or renderer under test;
- mocks that implement the asserted behavior, or one identical mock standing in
  for different APIs;
- fixtures that supply the receipt, admission, or callback ordering the owner
  should produce, or persistence asserted against a store the path never writes;
- capability tests that restate declared flags instead of exercising the
  delivery or acknowledgement the flag promises;
- negative controls that pass for an unrelated reason, such as a denial from a
  different guard or a rejection the production path never reaches;
- names or fixtures that promise more than the input exercises, such as a
  "retires the window" test asserting the window was not cleared.

## Value bar

Tests justify their maintenance cost by protecting behavior, a credible
regression, or an independently meaningful contract. In an audit, an existing
test that must change for behavior-preserving source reorganization is suspect,
not automatically deletable. New tests use the same independent-contract bar;
reject implementation coupling, not a meaningful public-contract assertion.

Read applicable project rules, the complete candidate test and its production
owner. Follow callers, sibling coverage, CI and history as needed to establish
the real contract and remaining proof; a small test edit does not require a
whole-system inventory. Check dependency source or types when they decide the
behavior being asserted.

## Discovery

Keep discovery read-only until the candidate is understood; a brief finding is
enough and does not create another approval gate for authorized edits. For broad scope,
group discovery along these boundaries; delegate only when the user or
applicable project instructions authorize it:

- core and packages (`src/`, `packages/`);
- plugins (`extensions/`);
- UI, apps, scripts, and tooling;
- a cross-cutting pattern sweep.

Outside campaign mode, prefer a few high-confidence candidates over a large
speculative inventory. Hunt for the [junk patterns](#junk-patterns).

## Retention bar

Keep a test when it independently enforces a public API, plugin SDK, protocol,
config, migration, storage, security, platform, default, prompt-byte, generated
cross-language, package, release, or architecture contract. Also keep:

- call ordering when order is observable behavior;
- regressions with a credible failure mode;
- source inspection when it is the cheapest independent guard: it fails when
  the contract changes (the user-facing key, byte, or path) and survives an
  identifier-only refactor;
- a retained test that fails on the baseline: treat it as a possible product
  bug, reproduce it, and repair the owner rather than deleting it.

Static or slow is not a deletion reason. A test that resembles implementation
may still be the independent contract; prove otherwise before removing it.

## Candidate evidence

Before deletion, establish the following applicable evidence; a short local
note is sufficient. Missing behavior or remaining-proof evidence blocks deletion:

- exact test name and location;
- what failure it can actually detect;
- non-test callers of the covered production or support seam;
- stronger remaining owner-boundary proof, or why no proof is needed;
- the reason the test or seam exists, using history where needed;
- production or test-support deletion unlocked;
- risk and the focused validation command.

## Edit shape

Choose one coherent owner-boundary batch. Delete obsolete test-only exports,
globals, wrappers, and dead production paths instead of preserving aliases.
Move retained regressions to their canonical owners. Consolidate repeated
package or dependency assertions into one generic contract.

Reduce unnecessary production seams while preserving behavior; line counts are
not a target. Do not replace deleted tests with implementation restatements or
delete uncertain candidates to increase cleanup counts.

## Validation

Do not edit the same source or tests while a verification run is using them.
Derive commands, runtimes, isolation and generated-file rules from the current
project's instructions, manifests and CI. Do not assume a test framework or
another repository's helper scripts. External services and devices follow
the task's existing authorization.

1. Run the smallest relevant owner and sibling tests using the project's
   actual test command. For a bug fix, show failure before and success after
   when reproducible; otherwise name the missing evidence without claiming
   the regression was reproduced.
2. For removed source greps or plan assertions, run the executable script or
   dry-run that owns the real contract.
3. Run the relevant static checks and `git diff --check`; do not format unrelated files.
4. Inspect the final diff for lost behavior coverage and newly orphaned
   production seams. Distinguish baseline failures from introduced failures.
5. Complete any review required by the project. Independent review is useful
   for broad deletions when authorized; no particular external skill is mandatory.

## Landing and continuation

Commit, push, open a PR, or land only under the applicable authorization and
project workflow. A test audit does not automatically start a publishing or
whole-repository cleanup campaign. If an authorized campaign continues,
refresh its actual base branch and changed files before the next batch.

## Handoff

默认运行目标案例与直接受影响的相关检查。扩大范围前说明要解决的具体风险；公共协议、基础设施或广泛共享逻辑变更可以合理扩大。适用的原缺陷、合法行为、关键边界和必需门禁已有充分证据就停止，不为数量或指标继续加测。清理只处理范围内已证明无效、完全重复或错误耦合的测试，先确认没有删除独立业务保护。

最终简洁报告以下事实，小任务可合并成几句话：

1. **结果**：已修复或验证的行为、尚未完成的部分。
2. **关键证据**：业务规则、实际入口、预期与实际结果，以及运行命令或可定位记录。
3. **修复前后**：原缺陷是否被捕获、修复后是否通过；无法核对就直说。
4. **验证边界**：真实依赖、替身、真实模型、Web、模拟器和真机分别验证到哪里；不适用项省略。
5. **停止依据**：为什么证据充分，或缺什么证据及最小下一步。

仅报告实际执行的检查，区分通过、失败、跳过、未执行和建议。清理任务另补删除类别、保留依据、生产简化与交付状态；单次验收不要求清理报告、行数对比或 PR 模板。
