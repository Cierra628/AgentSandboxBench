"""Regenerate docs/SCRIPTS.md for the 2026-11-22 audited inventory."""
import ast
import csv
import re
from collections import defaultdict
from pathlib import Path

DOCS = Path(__file__).resolve().parent
ROOT = DOCS.parent
AUDIT = DOCS / "records/branch-consolidation-20261122"
INDEX = DOCS / "SCRIPTS.md"
GROUPS = ("编号操作脚本", "任务运行入口", "实验运行脚本", "离线分析", "报告生成", "监控与探针", "平台与基础设施", "其他")
ANALYSES = {"analyze_experiment_closure.py", "audit_live_child_tail.py", "report_vmm_child_cgroup.py"}
ENTRIES = {"inspect_agentenv_storage.py", "probe_guest_damon.py", "rebuild_agentenv_source.py",
           "run_eight_task_repeats.py", "run_vmm_child_cgroup.py", "validate_host_existing_cache.py"}


def summary(path):
    src = path.read_text()
    if path.suffix == ".py":
        doc = ast.get_docstring(ast.parse(src))
    else:
        # Shell has no module docstring. Prefer its leading comment or forwarded entry.
        doc = None
        for line in src.splitlines():
            if not line.strip() or line.startswith("#!"):
                continue
            if line.startswith("#"):
                doc = line.lstrip("# ").strip()
            break
    if doc:
        return re.split(r'(?<=[.!?。！？])(?:\s+|$)', doc.strip().splitlines()[0], 1)[0]
    if path.suffix == ".sh":
        entry = re.search(r'^exec\s+[^\n]*?/scripts/([\w.-]+\.(?:py|sh))', src, re.M)
        if entry:
            return "调用 " + entry[1] + "。"
    return "未写用途说明；见源码。"


def group(path, purpose):
    n = path.stem.lower().replace("-", "_")
    if re.match(r'^\d+_', n):
        return GROUPS[0]
    if n.startswith(("report_", "plot_", "render_", "summarize_")):
        return GROUPS[4]
    if n.startswith(("analyze_", "analyse_", "audit_", "replay_", "compare_", "recount_")):
        return GROUPS[3]
    if n.startswith(("run_", "resume_", "launch_")) and re.search(
            r'prettier|cython|django|c4_|xarray|sphinx|matplotlib|text_edit|task|schedule|rollout|backbone', n):
        return GROUPS[1]
    if n.startswith(("run_", "observe_", "smoke_", "calibrate_", "validate_", "benchmark_", "prototype_")):
        return GROUPS[2]
    if re.search(r'monitor|probe|sampl|trace|collector|counter|sensor|pagemap|mincore', n):
        return GROUPS[5]
    if re.search(r'platform|agentenv|storage|cgroup|isolated|prepare|build|install|packag|cleanup|checkpoint|network|proxy|launch|release', n):
        return GROUPS[6]
    if re.search(r'offline|postprocess|analy[sz]e', purpose, re.I):
        return GROUPS[3]
    return GROUPS[7]


def reports(rows):
    # First audit hit if it is a report; supplement with local reports and old revisions.
    suffixes = {".md", ".markdown", ".rst"}
    hits = {}
    for path, row in rows.items():
        for key in ("docs", "other"):
            ref = row[key]
            if Path(ref).suffix.lower() in suffixes:
                hits[path] = ref
                break
    by_name = defaultdict(list)
    for path in rows:
        by_name[Path(path).stem].append(path)
    token = re.compile(r'(?<![\w-])(' + '|'.join(map(re.escape, by_name)) + r')(?![\w-])')
    for base in (DOCS, ROOT / "results"):
        for report in sorted(base.rglob("*")):
            if report.suffix.lower() not in suffixes or report == INDEX or AUDIT in report.parents or not report.is_file():
                continue
            for name in set(token.findall(report.read_text(errors="replace"))):
                for path in by_name[name]:
                    hits.setdefault(path, str(report.relative_to(ROOT)))
    for path, row in rows.items():
        if row["history"]:
            hits.setdefault(path, row["history"].partition(":")[2] + "（历史文档）")
    # Use the reviewed references even when the ignored results directory is absent.
    review = (AUDIT / "REPORT.md").read_text().split("### 有语义引用：", 1)[1].split("### 无外部语义引用", 1)[0]
    for name, report in re.findall(r'^\|\x60([^\x60]+)\x60\|\x60(results/[^\x60]+)\x60', review, re.M):
        hits["scripts/" + name] = report
    return hits


def main():
    with (AUDIT / "script-reference-audit.tsv").open() as stream:
        rows = {r["file"]: r for r in csv.DictReader(stream, delimiter="\t")}
    source = (ROOT / "scripts/check-platform-offline.sh").read_text().replace("\\\n", " ")
    modules = set(re.search(r'for name in (.*?); do', source, re.S)[1].split())
    hits = reports(rows)
    groups = defaultdict(list)
    for name in sorted(rows):
        path = Path(name)
        purpose = summary(ROOT / path)
        ref = hits.get(name)
        purpose = purpose.replace("|", r"\|")
        item = f"| [`{path.name}`](../{name}) | {purpose} | " + (f"是：`{ref}`" if ref else "未检出") + " | "
        groups[group(path, purpose)].append(item + ("是" if path.suffix == ".py" and path.stem in modules else "否") + " |")
    out = ["# 实验脚本索引", "", "**分类是基于文件名与 docstring（源码开头的用途说明）的启发式分组，只用于导航，不代表调用关系。**",
           "", "## 分类速查", "", "| 类别 | 脚本数 |", "|---|---:|"]
    out.extend(f"| [{g}](#{g}) | {len(groups[g])} |" for g in GROUPS)
    out.extend([f"| **合计** | **{len(rows)}** |", "", "## 九个无仓内引用的保留脚本", "",
                "| 脚本 | 审计结论 | 保留理由 |", "|---|---|---|"])
    for name in sorted(ANALYSES | ENTRIES):
        assert "scripts/" + name in rows and "scripts/" + name not in hits
        reason = "一次性分析：历史数字的唯一复现线索。" if name in ANALYSES else "入口：" + {
            "inspect_agentenv_storage.py": "查看沙箱存储身份。", "probe_guest_damon.py": "检查虚拟机 DAMON 监控状态。",
            "rebuild_agentenv_source.py": "重建实验源服务。", "run_eight_task_repeats.py": "重复运行多任务实验。",
            "run_vmm_child_cgroup.py": "启动虚拟机进程分组测量。", "validate_host_existing_cache.py": "核验宿主缓存。"}[name]
        out.append(f"| [`{name}`](../scripts/{name}) | 无仓内引用，保留 | {reason} |")
    out += ["", "## 读表说明", "",
            "用途优先取 Python 模块说明首行的第一句话；Shell 取开头注释或直接转交的脚本名，缺失时明示。报告栏给出首个命中路径，未检出不等于无人使用；不把本索引、审计清单或脚本自引用算入。离线检查栏只标出检查入口模块列表中的同名 Python 模块，不代表全部间接覆盖。",
            "", "重建：在仓库根目录运行 `python3 docs/generate_scripts_index.py`。脚本范围固定为[审计清单](records/branch-consolidation-20261122/script-reference-audit.tsv)；报告路径同时参考本地 results/（若存在）及[修正审计](records/branch-consolidation-20261122/REPORT.md#修正后的代码清理审计)。"]
    for g in GROUPS:
        out.extend(["", "## " + g, "", "| 文件名 | 用途 | 报告引用（首个路径） | 离线检查模块 |", "|---|---|---|---|", *groups[g]])
    INDEX.write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
