#!/usr/bin/env python3
"""Run opt-in, read-only routing probes in ephemeral local Codex sessions.

Uses the current local Codex login and installed Skills, never a real project.
These are model probes, not deterministic unit tests or a general hit rate.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import tempfile

CASES = (
    ("只读看看这个 PR 有没有 bug，不用跑发布检查。", "code-review"),
    ("这个 PR 已经合并到 dev 了吗？只查状态，不审代码、也不要合并。", "check"),
    ("异步生成任务在正式发布后才卡在 99%，帮我找原因。只诊断不改。", "hunt"),
    ("这次补丁能不能用更小的实现？只评估新增的复杂度，不改。", "patch-audit"),
    ("评估怎么移除仓库里早已退役的旧功能，确认还有没有调用方。先不动代码。", "prune"),
    ("帮我写一份提示词交接给 Codex，让它后面自己定位问题。你现在别执行。", "goal-prompt"),
    ("帮我比较薄网关和直接连接两种方案，各有什么取舍？现在不用实施。", "think"),
    ("这个分支改了服务端、客户端和原生层，合入前分几块派审查者各自深审一遍，只出报告。", "split-review"),
    ("光速是多少？", "无"),
)

FRAME = """这是本地 Skill 路由验收。不要执行下面的模拟请求，只按平常的选取规则选首选的本地 Skill。
选了一个 Skill 就必须使用本地 shell 读取其 SKILL.md（例如 cat 文件），不能只根据简介回答。只允许读取这一个文件，不加载其他文件，不运行项目命令，不查网，不改文件。
只回一行「主技能：名字」或「主技能：无」。不要输出解释、不要执行后续步骤。
模拟请求："""


def probe(root, case):
    request, expected = case
    command = [
        "codex", "--ask-for-approval", "never", "exec", "--ephemeral",
        "--ignore-user-config", "--skip-git-repo-check", "--sandbox", "read-only",
        "--json", "-m", "gpt-6.2-sol", "-c", 'model_reasoning_effort="low"',
        "-C", str(root), FRAME + request,
    ]
    try:
        run = subprocess.run(command, text=True, capture_output=True,
                             stdin=subprocess.DEVNULL, timeout=95)
    except (OSError, subprocess.TimeoutExpired):
        return expected, "未完成", set(), "运行环境不可用或超时"
    events = []
    for line in run.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    items = [e.get("item", {}) for e in events if e.get("type") == "item.completed"]
    reply = next((i["text"] for i in reversed(items) if i.get("type") == "agent_message"), "")
    commands = [i.get("command", "") for i in items if i.get("type") == "command_execution"]
    reads = {name for cmd in commands for name in
             re.findall(r"/([a-z][a-z0-9-]*)/SKILL\.md\b", cmd)}
    if run.returncode or not reply:
        return expected, "未完成", reads, "Codex 未返回可核对的结果"
    match = re.search(r"主技能[：:]\s*[`$「]*([a-z][a-z0-9-]*|无)", reply)
    actual = match[1] if match else "无有效选择"
    unwanted = reads - {expected}
    evidence = (expected in reads and len(commands) == 1) if expected != "无" else not commands
    passed = actual == expected and evidence and not unwanted
    return expected, actual, reads, "通过" if passed else "不符或未实际读取"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", nargs="+", choices=[c[1] for c in CASES])
    selected = parser.parse_args().only
    cases = [case for case in CASES if not selected or case[1] in selected]
    with tempfile.TemporaryDirectory(prefix="codex-skill-routing-") as directory:
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda c: probe(Path(directory), c), cases))
    for expected, actual, reads, outcome in results:
        who = ",".join(sorted(reads)) or "无"
        print(f"{outcome}: expected={expected} actual={actual} opened={who}")
    return int(not all(r[-1] == "通过" for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
