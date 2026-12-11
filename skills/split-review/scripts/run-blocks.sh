#!/bin/sh
# 用法: run-blocks.sh <codex|claude> <审查目录> <仓库路径> [模型] [推理强度]
# 对审查目录里每个 <块名>.prompt 并行运行一个只读审查进程，
# 写出 <块名>.out / .log / .exit，全部结束后打印每块的退出码和结论大小。
set -eu
[ $# -ge 3 ] || { echo "用法: $0 <codex|claude> <审查目录> <仓库路径> [模型] [推理强度]" >&2; exit 2; }
tool=$1
dir=$(cd "$2" && pwd)
repo=$(cd "$3" && pwd)
model=${4:-}
effort=${5:-}

case $tool in
  codex|claude) command -v "$tool" >/dev/null || { echo "未找到 $tool 命令" >&2; exit 1; } ;;
  *) echo "审查工具只能是 codex 或 claude" >&2; exit 2 ;;
esac
ls "$dir"/*.prompt >/dev/null 2>&1 || { echo "$dir 下没有 .prompt 文件" >&2; exit 1; }

review() {
  out=$2
  if [ "$tool" = codex ]; then
    set -- exec -s read-only -C "$repo" -c "model_reasoning_effort=\"${effort:-xhigh}\"" -o "$out"
    [ -n "$model" ] && set -- "$@" -m "$model"
    codex "$@" -
  else
    set -- -p --permission-mode plan \
      --allowedTools "Read Grep Glob Bash(git diff:*) Bash(git log:*) Bash(git show:*)"
    [ -n "$model" ] && set -- "$@" --model "$model"
    [ -n "$effort" ] && set -- "$@" --effort "$effort"
    (cd "$repo" && claude "$@") > "$out"
  fi
}

for p in "$dir"/*.prompt; do
  b=$(basename "$p" .prompt)
  (
    set +e
    review "$p" "$dir/$b.out" < "$p" > "$dir/$b.log" 2>&1
    echo $? > "$dir/$b.exit"
  ) &
  echo "已启动 $b"
done
wait

for p in "$dir"/*.prompt; do
  b=$(basename "$p" .prompt)
  size=$(wc -c < "$dir/$b.out" 2>/dev/null | tr -d ' ' || echo 0)
  echo "$b 退出码=$(cat "$dir/$b.exit" 2>/dev/null || echo ?) 结论字节=${size:-0}"
done
