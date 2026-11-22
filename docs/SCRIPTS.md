# 实验脚本索引

**分类是基于文件名与 docstring（源码开头的用途说明）的启发式分组，只用于导航，不代表调用关系。**

## 分类速查

| 类别 | 脚本数 |
|---|---:|
| [编号操作脚本](#编号操作脚本) | 48 |
| [任务运行入口](#任务运行入口) | 31 |
| [实验运行脚本](#实验运行脚本) | 161 |
| [离线分析](#离线分析) | 51 |
| [报告生成](#报告生成) | 124 |
| [监控与探针](#监控与探针) | 31 |
| [平台与基础设施](#平台与基础设施) | 43 |
| [其他](#其他) | 170 |
| **合计** | **659** |

## 九个无仓内引用的保留脚本

| 脚本 | 审计结论 | 保留理由 |
|---|---|---|
| [`analyze_experiment_closure.py`](../scripts/analyze_experiment_closure.py) | 无仓内引用，保留 | 一次性分析：历史数字的唯一复现线索。 |
| [`audit_live_child_tail.py`](../scripts/audit_live_child_tail.py) | 无仓内引用，保留 | 一次性分析：历史数字的唯一复现线索。 |
| [`inspect_agentenv_storage.py`](../scripts/inspect_agentenv_storage.py) | 无仓内引用，保留 | 入口：查看沙箱存储身份。 |
| [`probe_guest_damon.py`](../scripts/probe_guest_damon.py) | 无仓内引用，保留 | 入口：检查虚拟机 DAMON 监控状态。 |
| [`rebuild_agentenv_source.py`](../scripts/rebuild_agentenv_source.py) | 无仓内引用，保留 | 入口：重建实验源服务。 |
| [`report_vmm_child_cgroup.py`](../scripts/report_vmm_child_cgroup.py) | 无仓内引用，保留 | 一次性分析：历史数字的唯一复现线索。 |
| [`run_eight_task_repeats.py`](../scripts/run_eight_task_repeats.py) | 无仓内引用，保留 | 入口：重复运行多任务实验。 |
| [`run_vmm_child_cgroup.py`](../scripts/run_vmm_child_cgroup.py) | 无仓内引用，保留 | 入口：启动虚拟机进程分组测量。 |
| [`validate_host_existing_cache.py`](../scripts/validate_host_existing_cache.py) | 无仓内引用，保留 | 入口：核验宿主缓存。 |

## 读表说明

用途优先取 Python 模块说明首行的第一句话；Shell 取开头注释或直接转交的脚本名，缺失时明示。报告栏给出首个命中路径，未检出不等于无人使用；不把本索引、审计清单或脚本自引用算入。离线检查栏只标出检查入口模块列表中的同名 Python 模块，不代表全部间接覆盖。

重建：在仓库根目录运行 `python3 docs/generate_scripts_index.py`。脚本范围固定为[审计清单](records/branch-consolidation-20261122/script-reference-audit.tsv)；报告路径同时参考本地 results/（若存在）及[修正审计](records/branch-consolidation-20261122/REPORT.md#修正后的代码清理审计)。

## 编号操作脚本

| 文件名 | 用途 | 报告引用（首个路径） | 离线检查模块 |
|---|---|---|---|
| [`01-check-host.sh`](../scripts/01-check-host.sh) | Read-only host checks. | 是：`docs/SECOND_MACHINE_VALIDATION.md` | 否 |
| [`02-prepare-runtime.sh`](../scripts/02-prepare-runtime.sh) | Fetch the official image and load ublk for this boot only. | 是：`docs/SECOND_MACHINE_VALIDATION.md` | 否 |
| [`03-smoke-server.sh`](../scripts/03-smoke-server.sh) | Start one isolated Docker server; retain it for the sandbox smoke. | 是：`docs/SECOND_MACHINE_VALIDATION.md` | 否 |
| [`04-smoke-cold-sandbox.sh`](../scripts/04-smoke-cold-sandbox.sh) | Verify one real AgentENV cold sandbox through the released aenv CLI. | 是：`docs/records/CPU14_EARLY_HISTORY.md` | 否 |
| [`05-restart-server-host-proxy.sh`](../scripts/05-restart-server-host-proxy.sh) | Recreate only the AgentENV smoke container with host networking so its | 是：`docs/records/CPU14_EARLY_HISTORY.md` | 否 |
| [`06-smoke-template-sandbox.sh`](../scripts/06-smoke-template-sandbox.sh) | Verify the asynchronous template path, then start and execute one sandbox. | 是：`docs/records/CPU14_EARLY_HISTORY.md` | 否 |
| [`07-diagnose-template-build.sh`](../scripts/07-diagnose-template-build.sh) | Collect server-side evidence for a failed AgentENV template build. | 是：`docs/records/CPU14_EARLY_HISTORY.md` | 否 |
| [`08-pack-migration.sh`](../scripts/08-pack-migration.sh) | Private project handoff; excludes service credentials and build caches. | 是：`MIGRATION.md` | 否 |
| [`09-smoke-pause-resume.sh`](../scripts/09-smoke-pause-resume.sh) | One cold Alpine sandbox: verify guest process identity and state across pause/resume. | 是：`docs/records/CPU15_RESULTS.md` | 否 |
| [`10-run-official-python-example.sh`](../scripts/10-run-official-python-example.sh) | Execute the pinned upstream Python example against this experiment's server. | 是：`docs/records/KIMI_AGENTENV_EXAMPLE.md` | 否 |
| [`12-inventory-platform.py`](../scripts/12-inventory-platform.py) | Read-only host capability inventory; creates only a private evidence directory. | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`13-run-exp1.sh`](../scripts/13-run-exp1.sh) | 调用 run_exp1.py。 | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`14-fetch-research-sources.sh`](../scripts/14-fetch-research-sources.sh) | Fetch pinned sources without replacing existing checkouts or initializing nested gitlinks. | 是：`docs/COLLABORATION.md` | 否 |
| [`15-prewarm-exp1-image.sh`](../scripts/15-prewarm-exp1-image.sh) | Let the server convert Exp1's fixed OCI image outside the CLI's 120 s cold-start request. | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`16-run-exp1-checkpoint.sh`](../scripts/16-run-exp1-checkpoint.sh) | 调用 run_exp1_checkpoint.py。 | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`18-run-exp1-monitor-overhead.sh`](../scripts/18-run-exp1-monitor-overhead.sh) | 调用 run_exp1_monitor_pair.py。 | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`19-run-exp1-monitor-series.sh`](../scripts/19-run-exp1-monitor-series.sh) | 调用 run_exp1_monitor_series.py。 | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`20-analyze-exp1-monitor-series.sh`](../scripts/20-analyze-exp1-monitor-series.sh) | 调用 analyze_exp1_monitor_variance.py。 | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`21-run-exp1-monitor-aa.sh`](../scripts/21-run-exp1-monitor-aa.sh) | 调用 run_exp1_monitor_aa.py。 | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`22-run-exp1-monitor-block-smoke.sh`](../scripts/22-run-exp1-monitor-block-smoke.sh) | 调用 run_exp1_monitor_block_smoke.py。 | 未检出 | 否 |
| [`23-run-exp1-monitor-block-series.sh`](../scripts/23-run-exp1-monitor-block-series.sh) | 调用 run_exp1_monitor_block_series.py。 | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`24-run-exp1-monitor-calibration.sh`](../scripts/24-run-exp1-monitor-calibration.sh) | 调用 run_exp1_monitor_calibration.py。 | 是：`docs/records/CLOSEOUT_STATUS.md` | 否 |
| [`25-run-exp1-monitor-calibration-series.sh`](../scripts/25-run-exp1-monitor-calibration-series.sh) | 调用 run_exp1_monitor_calibration_series.py。 | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`26-audit-exp1-monitor-calibration.sh`](../scripts/26-audit-exp1-monitor-calibration.sh) | 调用 audit_exp1_monitor_calibration.py。 | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`27-calibrate-host-pfn.sh`](../scripts/27-calibrate-host-pfn.sh) | 调用 calibrate_host_pfn.py。 | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`28-smoke-vm-pfn.sh`](../scripts/28-smoke-vm-pfn.sh) | 调用 smoke_vm_pfn.py。 | 未检出 | 否 |
| [`29-calibrate-vm-files.sh`](../scripts/29-calibrate-vm-files.sh) | 调用 smoke_vm_pfn.py。 | 是：`docs/records/VM_FILE_CALIBRATION.md` | 否 |
| [`30-calibrate-snapshot-siblings.sh`](../scripts/30-calibrate-snapshot-siblings.sh) | 调用 calibrate_snapshot_siblings.py。 | 是：`docs/records/SNAPSHOT_SIBLING_CALIBRATION.md` | 否 |
| [`31-smoke-trenvx-dax.sh`](../scripts/31-smoke-trenvx-dax.sh) | 调用 smoke_trenvx_dax.py。 | 是：`docs/records/TRENVX_DAX_PRIMITIVES.md` | 否 |
| [`32-check-layer-fidelity.sh`](../scripts/32-check-layer-fidelity.sh) | 调用 check_layer_fidelity.py。 | 是：`docs/records/LAYER_FIDELITY.md` | 否 |
| [`33-check-sealed-guest.sh`](../scripts/33-check-sealed-guest.sh) | 调用 check_sealed_guest.py。 | 是：`docs/records/LAYER_FIDELITY.md` | 否 |
| [`34-check-online-upper.sh`](../scripts/34-check-online-upper.sh) | 调用 check_online_upper.py。 | 未检出 | 否 |
| [`35-check-online-ch-upper.sh`](../scripts/35-check-online-ch-upper.sh) | 调用 check_online_ch_upper.py。 | 是：`docs/records/ONLINE_UPPER_CONSISTENCY.md` | 否 |
| [`36-check-quiesced-upper.sh`](../scripts/36-check-quiesced-upper.sh) | 调用 check_online_ch_upper.py。 | 是：`docs/records/QUIESCED_UPPER_PROTOCOL.md` | 否 |
| [`37-closeout-exp1.sh`](../scripts/37-closeout-exp1.sh) | 调用 closeout_exp1.py。 | 是：`docs/records/CLOSEOUT_STATUS.md` | 否 |
| [`38-check-task-cgroup-upper.sh`](../scripts/38-check-task-cgroup-upper.sh) | 调用 check_online_ch_upper.py。 | 是：`docs/records/CLOSEOUT_STATUS.md` | 否 |
| [`39-smoke-trenvx-task-cgroup.py`](../scripts/39-smoke-trenvx-task-cgroup.py) | No-network QEMU TCG guest testing the real taskcgroup implementation. | 是：`docs/records/TRENVX_TASK_CGROUP_BACKEND.md` | 否 |
| [`40-apply-trenvx-task-cgroup.py`](../scripts/40-apply-trenvx-task-cgroup.py) | Apply/check only the recorded patches on the recorded research revisions. | 是：`docs/records/PLATFORM_PROGRESS_20260926.md` | 否 |
| [`41-verify-trenvx-server.sh`](../scripts/41-verify-trenvx-server.sh) | Small acceptance checks only: no shared service changes or host cgroup writes. | 是：`docs/STATUS.md` | 否 |
| [`42-prepare-python-clients.sh`](../scripts/42-prepare-python-clients.sh) | Install pinned SDKs in checkout-local venvs; never contacts a sandbox service. | 是：`docs/records/PLATFORM_PROGRESS_20260926.md` | 否 |
| [`43-build-trenvx-service.sh`](../scripts/43-build-trenvx-service.sh) | Build pinned service code into project-local runtime; do not start services. | 是：`docs/records/TRENVX_SERVICE_SMOKE.md` | 否 |
| [`44-smoke-trenvx-service.sh`](../scripts/44-smoke-trenvx-service.sh) | 调用 smoke_trenvx_service.py。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`45-replay-trenvx-exp1.sh`](../scripts/45-replay-trenvx-exp1.sh) | 调用 44-smoke-trenvx-service.sh。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`46-run-trenvx-exp1-monitor-pairs.py`](../scripts/46-run-trenvx-exp1-monitor-pairs.py) | Alternating Exp1 off/light pairs with per-arm correctness and storage checks. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`47-closeout-v1.sh`](../scripts/47-closeout-v1.sh) | Functional reproduction only; does not repeat the five monitoring groups. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`48-run-trenvx-persistent.sh`](../scripts/48-run-trenvx-persistent.sh) | 调用 run_trenvx_persistent_comparison.py。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`49-run-trenvx-runner-phases.sh`](../scripts/49-run-trenvx-runner-phases.sh) | 调用 run_trenvx_runner_phases.py。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`50-diagnose-trenvx-git.sh`](../scripts/50-diagnose-trenvx-git.sh) | 调用 45-replay-trenvx-exp1.sh。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |

## 任务运行入口

| 文件名 | 用途 | 报告引用（首个路径） | 离线检查模块 |
|---|---|---|---|
| [`run-c4-sampling-controls.sh`](../scripts/run-c4-sampling-controls.sh) | 调用 run_c4_sampling_controls.py。 | 是：`docs/records/EXTERNAL_C4_SAMPLING_CONTROLS.md` | 否 |
| [`run-light-rollout-pair.sh`](../scripts/run-light-rollout-pair.sh) | 未写用途说明；见源码。 | 是：`docs/records/HOST_FULL_SHARED_IMPLEMENTATION.md` | 否 |
| [`run-prettier-snapshot-cache-pair.sh`](../scripts/run-prettier-snapshot-cache-pair.sh) | One existing step-11 prefix and two original suffixes; private service only. | 是：`docs/records/PRETTIER_RAW_LAYER_CACHE.md` | 否 |
| [`run-schedule-smoke.sh`](../scripts/run-schedule-smoke.sh) | 调用 run_schedule_smoke.py。 | 是：`docs/COLLABORATOR_GUIDE.md` | 否 |
| [`run_c4_endpoint_controls.py`](../scripts/run_c4_endpoint_controls.py) | C4: three alternating on/off pairs for the explicit endpoint-metrics profile. | 是：`docs/records/C4_NEW_SAMPLING_REPEATS.md` | 否 |
| [`run_c4_parallel.py`](../scripts/run_c4_parallel.py) | Two C4 controllers in one owned service; each child owns only its guest. | 是：`docs/records/C4_PARALLEL_SAMPLING_PAIR.md` | 否 |
| [`run_c4_parallel_pair.py`](../scripts/run_c4_parallel_pair.py) | One C4 sampling pair, two concurrent guests per fresh private service. | 是：`docs/STATUS.md` | 否 |
| [`run_c4_pss_interval_pair.py`](../scripts/run_c4_pss_interval_pair.py) | One 1s/2s PSS comparison, two concurrent C4 guests per private service. | 是：`docs/records/VMM_PSS_INTERVAL.md` | 否 |
| [`run_c4_sampling_controls.py`](../scripts/run_c4_sampling_controls.py) | Two fixed external-task sampling pairs; isolated workflows own service and volume cleanup. | 是：`docs/records/EXTERNAL_CYTHON_SAMPLING_PLAN.md` | 否 |
| [`run_c4_schedule_matrix.py`](../scripts/run_c4_schedule_matrix.py) | Approved C4 seven-instance same-path matrix; three schedules, three repeats. | 是：`docs/records/C4_SCHEDULE_MATRIX.md` | 否 |
| [`run_cython_schedule_matrix.py`](../scripts/run_cython_schedule_matrix.py) | Approved Cython seven-instance same-path matrix; three schedules, three repeats. | 是：`docs/records/CYTHON_SCHEDULE_MATRIX.md` | 否 |
| [`run_django_schedule_matrix.py`](../scripts/run_django_schedule_matrix.py) | Approved Django original-path prefix reuse: three schedules, three repeats. | 是：`docs/records/DJANGO_SCHEDULE_MATRIX.md` | 否 |
| [`run_eight_task_repeats.py`](../scripts/run_eight_task_repeats.py) | Two additional sampled runs of seven tasks; reuse the four saved C4 runs. | 未检出 | 否 |
| [`run_light_rollout_pair.py`](../scripts/run_light_rollout_pair.py) | One Prettier GRPO and one BPO with explicit light guest and host counters. | 是：`docs/release/VALIDATION.md` | 否 |
| [`run_live_prettier_cache.py`](../scripts/run_live_prettier_cache.py) | Run one complete frozen Prettier path with private no-pause cache collection. | 是：`docs/USAGE.md` | 否 |
| [`run_matplotlib_schedule_matrix.py`](../scripts/run_matplotlib_schedule_matrix.py) | Approved Matplotlib seven-instance same-path matrix; three schedules, three repeats. | 是：`docs/records/MATPLOTLIB_SCHEDULE_MATRIX.md` | 否 |
| [`run_prettier6604.py`](../scripts/run_prettier6604.py) | One AgentENV backbone on an already-owned temporary isolated service. | 是：`docs/USAGE.md` | 否 |
| [`run_prettier6604_grpo.py`](../scripts/run_prettier6604_grpo.py) | Run sampled GRPO, BPO or TVCache paths on one owned isolated service. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`run_prettier_light_bpo.py`](../scripts/run_prettier_light_bpo.py) | One Prettier BPO with light lifecycle rounds, original checks and no retry. | 是：`docs/records/grpo-per-action-20261121/OFFLINE.md` | 否 |
| [`run_prettier_memory_scope.py`](../scripts/run_prettier_memory_scope.py) | One opt-in Prettier GRPO: prepare in a dedicated slice, VMMs born in children. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`run_prettier_sampling_pair.py`](../scripts/run_prettier_sampling_pair.py) | One Prettier GRPO pair: all sampling off, then full sampling plus endpoint PSS/P1. | 是：`docs/records/PRETTIER_NEW_SAMPLING_PAIR.md` | 否 |
| [`run_python_schedule.py`](../scripts/run_python_schedule.py) | Explicit seven-role tasks, including approved Django original-path prefix reuse. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`run_python_schedule_matrix.py`](../scripts/run_python_schedule_matrix.py) | Run the agreed two-task, three-schedule, three-repeat matrix; stop on failure. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`run_rollout_cache_calibration.py`](../scripts/run_rollout_cache_calibration.py) | One source plus one restored guest; exercise cache-session lifecycle once. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`run_schedule_layer_repeats.py`](../scripts/run_schedule_layer_repeats.py) | Nine rotating Prettier runs with explicit endpoint cache layers; no retries. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`run_schedule_repeats.py`](../scripts/run_schedule_repeats.py) | Three new Prettier runs per schedule, rotating order; stop on first failure. | 是：`docs/records/SCHEDULE_METRICS.md` | 否 |
| [`run_schedule_smoke.py`](../scripts/run_schedule_smoke.py) | Exactly one full Prettier seven-role run per schedule; stop on the first failure. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`run_sphinx_command_diagnostic.py`](../scripts/run_sphinx_command_diagnostic.py) | Thirteen original Sphinx actions, then isolated repeats of the slow command. | 是：`docs/records/PYTHON_LOCAL_NO_PROXY_SAMPLING_PLAN.md` | 否 |
| [`run_task_metrics_smoke.py`](../scripts/run_task_metrics_smoke.py) | Three short Sphinx cases on one owned service; calibration before formal controls. | 未检出 | 否 |
| [`run_text_editing_schedule_matrix.py`](../scripts/run_text_editing_schedule_matrix.py) | Approved text editing seven-instance same-path matrix; three schedules, three repeats. | 是：`docs/records/TEXT_EDITING_SCHEDULE_MATRIX.md` | 否 |
| [`run_xarray6992.py`](../scripts/run_xarray6992.py) | Replay one pinned Xarray backbone on an owned isolated AgentENV service. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |

## 实验运行脚本

| 文件名 | 用途 | 报告引用（首个路径） | 离线检查模块 |
|---|---|---|---|
| [`benchmark_mincore_count.py`](../scripts/benchmark_mincore_count.py) | Compare old/new CPU work on synthetic mincore vectors, never file data. | 是：`docs/records/MULTI_HOST_OVERHEAD.md` | 否 |
| [`benchmark_provider_accounting.py`](../scripts/benchmark_provider_accounting.py) | Compare saved provider counting CPU and exact results; no live access. | 是：`docs/records/PROVIDER_ACCOUNTING_OPTIMIZED.md` | 否 |
| [`benchmark_snapshot_offsets.py`](../scripts/benchmark_snapshot_offsets.py) | One paired offline pass over the saved 10 points; no live/device operations. | 是：`docs/records/PROVIDER_OFFSET_BATCH.md` | 否 |
| [`calibrate_directory_profile.py`](../scripts/calibrate_directory_profile.py) | Calibrate buffered libc timing in a disposable, owned AgentENV guest. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`calibrate_file_physical.py`](../scripts/calibrate_file_physical.py) | Small host calibration reusing calibrate_host_pfn.worker; no VM/service. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`calibrate_git_host_wait.py`](../scripts/calibrate_git_host_wait.py) | Calibrate owned-vCPU tracing or per-Git timing on a warm fixture before Exp1. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`calibrate_guest_collector.py`](../scripts/calibrate_guest_collector.py) | One owned VM, fixed-work guest collector controls; host periodic sampling disabled. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`calibrate_host_pfn.py`](../scripts/calibrate_host_pfn.py) | Host-only live fixture for the senior PFN joiner; synthetic guest slots, no VM. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`calibrate_owned_thread_wait.py`](../scripts/calibrate_owned_thread_wait.py) | Own-child calibration: compare sleeping with runnable competition on one CPU. | 未检出 | 否 |
| [`calibrate_runner_phases.py`](../scripts/calibrate_runner_phases.py) | Calibrate runner timestamps and outer clock in an owned warm-fixture guest. | 未检出 | 否 |
| [`calibrate_snapshot_siblings.py`](../scripts/calibrate_snapshot_siblings.py) | One snapshot, two restored VMs, and archived known-file PFN comparisons. | 未检出 | 否 |
| [`calibrate_trenvx_runner.py`](../scripts/calibrate_trenvx_runner.py) | Small owned guest fixture: validate runner probes without a performance gate. | 未检出 | 否 |
| [`calibrate_whole_backing_cache.py`](../scripts/calibrate_whole_backing_cache.py) | Bounded owned 16 MiB backing-cache calibration; no cache drop or VM. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`observe-storage.sh`](../scripts/observe-storage.sh) | 调用 storage_observer.py。 | 是：`docs/USAGE.md` | 否 |
| [`observe_fast_export_pause.sh`](../scripts/observe_fast_export_pause.sh) | One private service, one native restore, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`observe_immediate_image_layers.sh`](../scripts/observe_immediate_image_layers.sh) | One private service, one native restore, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`observe_paused_four_sources.sh`](../scripts/observe_paused_four_sources.sh) | One private service, one native restore, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`observe_paused_host_layer.sh`](../scripts/observe_paused_host_layer.sh) | One private service, one native restore, no guest workload during observation. | 是：`docs/records/paused-host-cache-20261119/REPORT.md` | 否 |
| [`observe_paused_native.sh`](../scripts/observe_paused_native.sh) | One private service, one native restore, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`observe_paused_process.sh`](../scripts/observe_paused_process.sh) | One private service, seven concurrent native restores, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`observe_paused_vm_drives.sh`](../scripts/observe_paused_vm_drives.sh) | One private service, one native restore, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`observe_provider_slot_lifetime.sh`](../scripts/observe_provider_slot_lifetime.sh) | One private service, seven concurrent native restores, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`observe_restore_export_ready.sh`](../scripts/observe_restore_export_ready.sh) | One private service, one native restore, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`observe_seven_paused_export.sh`](../scripts/observe_seven_paused_export.sh) | One private service, seven concurrent native restores, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`observe_seven_paused_serial.sh`](../scripts/observe_seven_paused_serial.sh) | One private service, seven concurrent native restores, no guest workload during observation. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`prototype_boundary_memory.py`](../scripts/prototype_boundary_memory.py) | Boundary memory helper for the local prototype and explicit merged-timer GRPO. | 是：`docs/records/GRPO_BOUNDARY_MEMINFO_INTEGRATION.md` | 否 |
| [`run-agentenv-file-inventory.sh`](../scripts/run-agentenv-file-inventory.sh) | 未写用途说明；见源码。 | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`run-agentenv-kernel-cache.sh`](../scripts/run-agentenv-kernel-cache.sh) | 未写用途说明；见源码。 | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`run-agentenv-paused-cache.sh`](../scripts/run-agentenv-paused-cache.sh) | 未写用途说明；见源码。 | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`run-cache-capacity-same-snapshot.sh`](../scripts/run-cache-capacity-same-snapshot.sh) | One common checkpoint, then 64 and 128 MiB targets in the same private service. | 是：`docs/STATUS.md` | 否 |
| [`run-external-sampling-controls.sh`](../scripts/run-external-sampling-controls.sh) | 调用 run_c4_sampling_controls.py。 | 是：`docs/records/EXTERNAL_CYTHON_SAMPLING_IMPLEMENTATION.md` | 否 |
| [`run-external-workload-light.sh`](../scripts/run-external-workload-light.sh) | 调用 run_host_external_workload.py。 | 是：`docs/COLLABORATOR_GUIDE.md` | 否 |
| [`run-grpo-light-pair.sh`](../scripts/run-grpo-light-pair.sh) | 调用 run_grpo_light_pair.py。 | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`run-grpo-light-series.sh`](../scripts/run-grpo-light-series.sh) | 调用 run_grpo_light_series.py。 | 是：`docs/records/GRPO_LIGHT_TEN_PAIRS.md` | 否 |
| [`run-grpo-local-no-proxy-controls.sh`](../scripts/run-grpo-local-no-proxy-controls.sh) | 未写用途说明；见源码。 | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`run-guest-collector-calibration.sh`](../scripts/run-guest-collector-calibration.sh) | 调用 run_guest_collector_calibration.py。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run-host-creation-controls.sh`](../scripts/run-host-creation-controls.sh) | 调用 run_host_creation_controls.py。 | 是：`docs/records/EXTERNAL_DJANGO_HOST_CREATION_CONTROLS.md` | 否 |
| [`run-host-deleted-backing.sh`](../scripts/run-host-deleted-backing.sh) | 调用 validate_host_deleted_backing.py。 | 是：`docs/USAGE.md` | 否 |
| [`run-host-density.sh`](../scripts/run-host-density.sh) | 未写用途说明；见源码。 | 是：`docs/records/EXTERNAL_CALL_TIMING.md` | 否 |
| [`run-host-file-monitor.sh`](../scripts/run-host-file-monitor.sh) | 调用 run_host_file_workflow.py。 | 是：`docs/COLLABORATOR_GUIDE.md` | 否 |
| [`run-host-full-rootfs.sh`](../scripts/run-host-full-rootfs.sh) | 调用 run_host_full_rootfs.py。 | 是：`docs/records/HOST_BPO_COPY_IMPLEMENTATION.md` | 否 |
| [`run-host-loop-accounting.sh`](../scripts/run-host-loop-accounting.sh) | 调用 run_host_loop_accounting.py。 | 是：`docs/records/HOST_LOOP_ACCOUNTING.md` | 否 |
| [`run-host-prefix-compare.sh`](../scripts/run-host-prefix-compare.sh) | 未写用途说明；见源码。 | 是：`docs/records/HOST_PREFIX_COMPARISON.md` | 否 |
| [`run-host-private-files.sh`](../scripts/run-host-private-files.sh) | 调用 run_host_private_files.py。 | 是：`docs/records/HOST_COLD_FILE_READ.md` | 否 |
| [`run-host-query-control.sh`](../scripts/run-host-query-control.sh) | 调用 run_host_query_control.py。 | 是：`docs/records/HOST_QUERY_CONTROL.md` | 否 |
| [`run-host-shared-repeats.sh`](../scripts/run-host-shared-repeats.sh) | 调用 run_host_shared_repeats.py。 | 是：`docs/records/HOST_SHARED_FILE_REPEATS.md` | 否 |
| [`run-kernel-analysis-controls.sh`](../scripts/run-kernel-analysis-controls.sh) | 调用 run_whole_analysis_controls.py。 | 是：`docs/records/ACCEPTANCE_REVIEW_20261001.md` | 否 |
| [`run-light-monitor-controls.sh`](../scripts/run-light-monitor-controls.sh) | 未写用途说明；见源码。 | 是：`docs/records/LIGHT_MONITOR_CONTROLS.md` | 否 |
| [`run-provider-slot-protocol.sh`](../scripts/run-provider-slot-protocol.sh) | One tiny default/GET_DATA device comparison, without VM or existing services. | 是：`docs/records/PROVIDER_GET_DATA_VALIDATION.md` | 否 |
| [`run-python-cache-baselines.sh`](../scripts/run-python-cache-baselines.sh) | One no-reclaim baseline per Python task; no capacity-target runs. | 是：`docs/USAGE.md` | 否 |
| [`run-python-cache-repeats.sh`](../scripts/run-python-cache-repeats.sh) | Fixed 36-run comparison; uses the existing isolated task entries. | 是：`docs/STATUS.md` | 否 |
| [`run-python-cache-targets.sh`](../scripts/run-python-cache-targets.sh) | Four approved Python targets; reuse the completed no-reclaim baselines. | 是：`docs/USAGE.md` | 否 |
| [`run-startup-sampling-controls.sh`](../scripts/run-startup-sampling-controls.sh) | 调用 run_startup_sampling_controls.py。 | 是：`docs/records/COLD_START_METRICS_VALIDATION.md` | 否 |
| [`run-trenvx-checkpoint-monitoring.sh`](../scripts/run-trenvx-checkpoint-monitoring.sh) | 未写用途说明；见源码。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run-trenvx-combined-controls.sh`](../scripts/run-trenvx-combined-controls.sh) | 调用 run_trenvx_combined_controls.py。 | 是：`docs/records/ACCEPTANCE_REVIEW_20261001.md` | 否 |
| [`run-trenvx-file-origins.sh`](../scripts/run-trenvx-file-origins.sh) | 未写用途说明；见源码。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run-trenvx-fixed-identity.sh`](../scripts/run-trenvx-fixed-identity.sh) | 调用 run_trenvx_fixed_identity.py。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run-trenvx-kernel-cache.sh`](../scripts/run-trenvx-kernel-cache.sh) | 未写用途说明；见源码。 | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`run-trenvx-paused-cache.sh`](../scripts/run-trenvx-paused-cache.sh) | 未写用途说明；见源码。 | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`run-whole-analysis-controls.sh`](../scripts/run-whole-analysis-controls.sh) | 调用 run_whole_analysis_controls.py。 | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_cpu_frequency_abba.py`](../scripts/run_cpu_frequency_abba.py) | Run the authorized four-replay ABBA diagnostic, stopping on any failed check. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_density_guests.py`](../scripts/run_density_guests.py) | Identical complete Prettier paths on one fresh service, with two file queries. | 未检出 | 否 |
| [`run_exp1.py`](../scripts/run_exp1.py) | Small ownership/configuration wrapper around the senior repository's Exp1. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`run_exp1_checkpoint.py`](../scripts/run_exp1_checkpoint.py) | Replay Exp1 around one persistent AgentENV snapshot and verify continuation. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_exp1_monitor_aa.py`](../scripts/run_exp1_monitor_aa.py) | Ten correctness-checked Exp1 A/A pairs with both sampling modes disabled. | 未检出 | 否 |
| [`run_exp1_monitor_balanced.py`](../scripts/run_exp1_monitor_balanced.py) | Same-batch AA/AB, mirrored random order, complete frozen Exp1 replays. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_exp1_monitor_block_series.py`](../scripts/run_exp1_monitor_block_series.py) | Ten alternating ABBA/BAAB blocks; reuse the passed first-block smoke. | 未检出 | 否 |
| [`run_exp1_monitor_block_smoke.py`](../scripts/run_exp1_monitor_block_smoke.py) | One ABBA block of four independent Exp1 replays; method smoke only. | 未检出 | 否 |
| [`run_exp1_monitor_calibration.py`](../scripts/run_exp1_monitor_calibration.py) | Same-VM calibration using repeated frozen Exp1 action 024 after full replay. | 是：`docs/records/CLOSEOUT_STATUS.md` | 否 |
| [`run_exp1_monitor_calibration_series.py`](../scripts/run_exp1_monitor_calibration_series.py) | Four independent same-VM calibrations with balanced phase order. | 未检出 | 否 |
| [`run_exp1_monitor_pair.py`](../scripts/run_exp1_monitor_pair.py) | One correctness-checked Exp1 pair: sampling off, then 100 ms sampling. | 未检出 | 否 |
| [`run_exp1_monitor_series.py`](../scripts/run_exp1_monitor_series.py) | Ten sequential, correctness-checked Exp1 pairs for light host-monitor overhead. | 未检出 | 否 |
| [`run_exp1_official_control.py`](../scripts/run_exp1_official_control.py) | Official task negative control in one disposable, explicitly owned AgentENV VM. | 未检出 | 否 |
| [`run_exp2.py`](../scripts/run_exp2.py) | Reuse the pinned Exp2 four-round runner on one owned AgentENV service. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`run_exp2_trenvx.py`](../scripts/run_exp2_trenvx.py) | Original TrEnv-X Exp2 snapshot promotion on a private service and fixed volume. | 未检出 | 否 |
| [`run_external_workload.py`](../scripts/run_external_workload.py) | Run one pinned external workload inside the established owned service lifecycle. | 是：`docs/records/C4_PARALLEL_SAMPLING_PAIR.md` | 否 |
| [`run_fast_export_pause.py`](../scripts/run_fast_export_pause.py) | One paused host-only four-source sweep between two guest publications. | 是：`docs/records/paused-union-reference-20261119/REPORT.md` | 否 |
| [`run_fixed_frequency_monitor_smoke.py`](../scripts/run_fixed_frequency_monitor_smoke.py) | Fixed-frequency Exp1 monitoring: four smoke replays or one balanced eight-replay group. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_grpo_light_pair.py`](../scripts/run_grpo_light_pair.py) | One seven-guest GRPO sampling pair; the existing workflow owns VM/storage cleanup. | 是：`docs/records/GRPO_CREATE_SETUP_OFFLINE.md` | 否 |
| [`run_grpo_light_series.py`](../scripts/run_grpo_light_series.py) | Ten additional GRPO sampling pairs, alternating order; reuse the proven pair runner. | 未检出 | 否 |
| [`run_grpo_local_no_proxy_controls.py`](../scripts/run_grpo_local_no_proxy_controls.py) | Two fixed local Prettier GRPO pairs: sampling, boundary vmstat or boundary meminfo. | 是：`docs/records/GRPO_LOCAL_BOUNDARY_VMSTAT_OFFLINE.md` | 否 |
| [`run_guest_cache_capacity.py`](../scripts/run_guest_cache_capacity.py) | One private guest: capability check and continuous cache-target validation. | 未检出 | 否 |
| [`run_guest_cache_child.py`](../scripts/run_guest_cache_child.py) | One running child VMM: cache metadata, host PFNs and explicit file eviction. | 是：`results/cache-metadata-scheme-offline-20261115T145615Z/REPORT.md` | 否 |
| [`run_guest_cache_metadata.py`](../scripts/run_guest_cache_metadata.py) | Private AgentENV: pair complete boot-time cache metadata with live host PFNs. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`run_guest_cache_start.py`](../scripts/run_guest_cache_start.py) | Run the agreed preserve/drop/drop/preserve initial-cache comparison. | 是：`docs/records/CACHE_CONTROL_SUMMARY.md` | 否 |
| [`run_guest_cache_two_children.py`](../scripts/run_guest_cache_two_children.py) | Two private running VMMs: separate cache identities and asymmetric eviction. | 是：`docs/records/LIVE_CACHE_CHILD_SCOPE.md` | 否 |
| [`run_guest_collector_calibration.py`](../scripts/run_guest_collector_calibration.py) | Bounded one-VM collector calibration followed by one complete functional Exp1 replay. | 未检出 | 否 |
| [`run_guest_light_memory.py`](../scripts/run_guest_light_memory.py) | Two or seven private VMMs, bounded local writes; no guest or host page probes. | 是：`docs/records/grpo-per-action-20261121/REPORT.md` | 否 |
| [`run_guest_metrics_comparison.py`](../scripts/run_guest_metrics_comparison.py) | Bounded frozen Exp1 comparison of original guest/host sampling, no new threshold. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_host_creation_controls.py`](../scripts/run_host_creation_controls.py) | Run fixed Django host-only creation controls in one owned service and slice. | 是：`docs/records/EXTERNAL_DJANGO_HOST_CREATION_CONTROLS.md` | 否 |
| [`run_host_density.py`](../scripts/run_host_density.py) | Fixed density runs on fresh cgroups/services; pinned local Prettier/C4 input. | 未检出 | 否 |
| [`run_host_exp1_light.py`](../scripts/run_host_exp1_light.py) | One isolated original Exp1 task; guest meminfo and host current only. | 未检出 | 否 |
| [`run_host_external_workload.py`](../scripts/run_host_external_workload.py) | Host/guest measurement for pinned external single-path replays. | 是：`docs/records/EXTERNAL_C4_IMPLEMENTATION.md` | 否 |
| [`run_host_file_pair.py`](../scripts/run_host_file_pair.py) | Bounded host checks: a cold pair, or one checkpoint with N=1/N=2 restores. | 未检出 | 否 |
| [`run_host_file_restore.py`](../scripts/run_host_file_restore.py) | Light host measurements for one checkpoint, then one and two restored guests. | 是：`docs/records/HOST_DELETED_BACKING_INTEGRATION.md` | 否 |
| [`run_host_file_workflow.py`](../scripts/run_host_file_workflow.py) | Create an owned systemd slice before input preparation or any guest process. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`run_host_full_rootfs.py`](../scripts/run_host_full_rootfs.py) | Explicit complete GRPO/BPO pair, using the existing private-service lifecycle. | 是：`docs/records/HOST_GRPO_COLD_REPEATS.md` | 否 |
| [`run_host_independent_pair.py`](../scripts/run_host_independent_pair.py) | One original step-11 snapshot; independent writable N=1/N=2 services, 41 actions. | 是：`docs/records/HOST_FILE_SHORTFALL_ANALYSIS.md` | 否 |
| [`run_host_loop_accounting.py`](../scripts/run_host_loop_accounting.py) | Small loop accounting checks and staged initialization; no sandbox or cache flush. | 未检出 | 否 |
| [`run_host_prefix_compare.py`](../scripts/run_host_prefix_compare.py) | One cold guest versus seven; same 11-action prefix, light counters and object checks. | 未检出 | 否 |
| [`run_host_private_files.py`](../scripts/run_host_private_files.py) | One real shared/private 19-file pair; existing isolated runners own each service. | 未检出 | 否 |
| [`run_host_query_control.py`](../scripts/run_host_query_control.py) | One shared GRPO pair: P0/P1 residency off then on, all other sampling unchanged. | 未检出 | 否 |
| [`run_host_rootfs_short.py`](../scripts/run_host_rootfs_short.py) | Reuse one exported checkpoint for two original short suffixes and shared files. | 是：`docs/records/HOST_ROOTFS_SHORT_VALIDATION.md` | 否 |
| [`run_host_scaling.py`](../scripts/run_host_scaling.py) | Use the existing isolated service lifecycle for one cumulative guest sequence. | 是：`docs/records/HOST_PERSISTENT_INPUT_IMPLEMENTATION.md` | 否 |
| [`run_host_shared_repeats.py`](../scripts/run_host_shared_repeats.py) | Five fixed Prettier prefix sequences; one fresh group/service per repetition. | 未检出 | 否 |
| [`run_host_tool_replay.py`](../scripts/run_host_tool_replay.py) | One frozen tool task with guest meminfo and host current; no PSS or mincore. | 未检出 | 否 |
| [`run_immediate_image_layers.py`](../scripts/run_immediate_image_layers.py) | Observe every fixed rootfs lower after an immediate in-place Firecracker pause. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`run_light_monitor_controls.py`](../scripts/run_light_monitor_controls.py) | Three fixed paired controls per task; existing isolated runners own task resources. | 是：`docs/COLLABORATOR_GUIDE.md` | 否 |
| [`run_live_child_calibration.py`](../scripts/run_live_child_calibration.py) | One opt-in calibration in its own slice; no task matrix, pause or retry. | 是：`docs/records/CACHE_PAGE_ATTRIBUTION_SCHEME.md` | 否 |
| [`run_loop_memcg_diagnostic.py`](../scripts/run_loop_memcg_diagnostic.py) | One small buffered loop diagnostic, no mount or guest; exact-inode owner query. | 是：`results/loop-memcg-diagnostic-20261115T103706Z/REPORT.md` | 否 |
| [`run_native_checkpoint.py`](../scripts/run_native_checkpoint.py) | Capture at two real tool steps or restore a native checkpoint in a new private service. | 是：`docs/USAGE.md` | 否 |
| [`run_native_checkpoint_workflow.py`](../scripts/run_native_checkpoint_workflow.py) | Prepared-host native checkpoint archive and restore through separate owned services. | 未检出 | 否 |
| [`run_paused_four_sources.py`](../scripts/run_paused_four_sources.py) | One paused host-only four-source sweep between two guest publications. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`run_paused_host_cache.py`](../scripts/run_paused_host_cache.py) | Observe file-offset residency of one restored VMM's immutable memory lower. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`run_paused_native.py`](../scripts/run_paused_native.py) | Invoke the unmodified page collector with guest access explicitly disabled. | 未检出 | 否 |
| [`run_paused_process.py`](../scripts/run_paused_process.py) | 未写用途说明；见源码。 | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`run_paused_vm_drives.py`](../scripts/run_paused_vm_drives.py) | Inventory and query only the drives returned by the paused VMM. | 未检出 | 否 |
| [`run_persistent_metrics_comparison.py`](../scripts/run_persistent_metrics_comparison.py) | Bounded factorial sampler comparison with matched off/off controls. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_python_cache_repeats.py`](../scripts/run_python_cache_repeats.py) | Run the agreed six-round Python cache comparison through existing task entries. | 未检出 | 否 |
| [`run_restore_export_ready.py`](../scripts/run_restore_export_ready.py) | Time the normal single-restore preparation; never request a cache publication. | 未检出 | 否 |
| [`run_runtime_monitor_pairs.py`](../scripts/run_runtime_monitor_pairs.py) | Matched complete Sphinx runs; quantify lightweight guest + host memory monitoring. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`run_runtime_monitor_smoke.py`](../scripts/run_runtime_monitor_smoke.py) | Owned VMs, frozen Sphinx prefix, two snapshot children and continuous performance sampling. | 未检出 | 否 |
| [`run_seven_paused_export.py`](../scripts/run_seven_paused_export.py) | One paused round, with two shared tracer processes and two device-level provider frames. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`run_seven_paused_serial.py`](../scripts/run_seven_paused_serial.py) | One paused round, with two shared tracer processes and two device-level provider frames per serial reader. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`run_snapshot_cache_calibration.py`](../scripts/run_snapshot_cache_calibration.py) | One private restore calibration for no-fault snapshot residency measurements. | 未检出 | 否 |
| [`run_snapshot_cache_pair.py`](../scripts/run_snapshot_cache_pair.py) | One pair of restored guests: shared reads then different file modifications. | 未检出 | 否 |
| [`run_startup_sampling_controls.py`](../scripts/run_startup_sampling_controls.py) | Three alternating startup-only sampling controls; existing isolation owns each volume. | 未检出 | 否 |
| [`run_tool_capture.py`](../scripts/run_tool_capture.py) | Capture configured model/shell tools and replay frozen calls in clean VMs. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`run_trenvx_checkpoint_monitoring.py`](../scripts/run_trenvx_checkpoint_monitoring.py) | One owned step-022 restore with persistent metrics and declared-file analysis. | 未检出 | 否 |
| [`run_trenvx_combined_controls.py`](../scripts/run_trenvx_combined_controls.py) | Five ordered off/on pairs for declared TrEnv-X monitoring combinations. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_trenvx_file_origins.py`](../scripts/run_trenvx_file_origins.py) | One private full Exp1 replay with post-task merged-file source verification. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`run_trenvx_fixed_identity.py`](../scripts/run_trenvx_fixed_identity.py) | One functional smoke, then at most four ABBA sampler controls; no retries. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_trenvx_monitor_balanced.py`](../scripts/run_trenvx_monitor_balanced.py) | Bounded TrEnv-X same-batch monitoring controls; discard successful private images. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`run_trenvx_persistent_comparison.py`](../scripts/run_trenvx_persistent_comparison.py) | Bounded persistent guest/host sampler controls on owned TrEnv-X instances. | 未检出 | 否 |
| [`run_trenvx_runner_phases.py`](../scripts/run_trenvx_runner_phases.py) | At most four serial diagnostic replays, with fixture calibration in the first VM. | 未检出 | 否 |
| [`run_vmm_child_cgroup.py`](../scripts/run_vmm_child_cgroup.py) | One explicit Prettier GRPO run after the saved mincore and clone checks. | 未检出 | 否 |
| [`run_whole_analysis_controls.py`](../scripts/run_whole_analysis_controls.py) | Five matched pairs; periodic sampling stays on, only whole-cache analysis changes. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`smoke_agentenv_whole_cache.py`](../scripts/smoke_agentenv_whole_cache.py) | One isolated AgentENV VM: whole-cache boundaries, replay and post-scan checks. | 未检出 | 否 |
| [`smoke_trenvx_ch_capture.py`](../scripts/smoke_trenvx_ch_capture.py) | Exercise the installed VMM's KVM setup, rejecting /dev/null as its kernel. | 未检出 | 否 |
| [`smoke_trenvx_dax.py`](../scripts/smoke_trenvx_dax.py) | Network-free CH/virtio-pmem fixture; not a TrEnv-X lifecycle acceptance test. | 未检出 | 否 |
| [`smoke_trenvx_kvm_capture.py`](../scripts/smoke_trenvx_kvm_capture.py) | Bounded KVM registration fixture; no guest boot or shared service. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`smoke_trenvx_service.py`](../scripts/smoke_trenvx_service.py) | One isolated full-service file-checkpoint smoke; no performance claims. | 未检出 | 否 |
| [`smoke_vm_pfn.py`](../scripts/smoke_vm_pfn.py) | One owned 4 GiB VM: capture successful KVM slots and join guest file PFNs. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`validate-isolated-storage.sh`](../scripts/validate-isolated-storage.sh) | One owned temporary storage validation with a bounded runtime. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`validate-isolated-trenvx.sh`](../scripts/validate-isolated-trenvx.sh) | One owned temporary storage validation; explicit confirmed window required. | 是：`docs/USAGE.md` | 否 |
| [`validate-runtime-command.sh`](../scripts/validate-runtime-command.sh) | Short command diagnosis in one owned 8 GiB volume; no full trajectory repeat. | 是：`docs/USAGE.md` | 否 |
| [`validate-runtime-grpo.sh`](../scripts/validate-runtime-grpo.sh) | Seven fresh 2 CPU / 4096 MiB roots; converted cache copied into a fixed 16 GiB volume. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`validate-runtime-monitor.sh`](../scripts/validate-runtime-monitor.sh) | Default: restore smoke. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`validate-runtime-pairs.sh`](../scripts/validate-runtime-pairs.sh) | Five pairs by default, alternating which monitoring mode runs first. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`validate_cpu_frequency_recovery.py`](../scripts/validate_cpu_frequency_recovery.py) | Short live checks of the four CPU policies authorized for this experiment. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`validate_guest_perf_scope.py`](../scripts/validate_guest_perf_scope.py) | Calibrate host/guest counter filtering against a fixed instruction loop in an owned VM. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`validate_guest_source_offsets.py`](../scripts/validate_guest_source_offsets.py) | Compare new raw-layer offsets with a saved capture, without live queries. | 是：`docs/records/GUEST_SOURCE_OFFSETS.md` | 否 |
| [`validate_host_deleted_backing.py`](../scripts/validate_host_deleted_backing.py) | One bounded sub-MiB self-owned memfd/dev-zero fixture; no sandbox or task I/O. | 是：`docs/records/HOST_DELETED_BACKING_VALIDATION.md` | 否 |
| [`validate_host_existing_cache.py`](../scripts/validate_host_existing_cache.py) | One sparse self-owned file, two live cgroups; no sandbox or task payload I/O. | 未检出 | 否 |
| [`validate_host_file_pfn.py`](../scripts/validate_host_file_pfn.py) | One explicit positive calibration: 64 KiB synthetic disk file, no VM. | 是：`results/host-backing-pfn-offline-20261116T070943Z/REPORT.md` | 否 |
| [`validate_host_page_charge.py`](../scripts/validate_host_page_charge.py) | One small two-cgroup online/offline calibration; no AgentENV/VM or old data writes. | 是：`results/host-page-charge-20261117T052018Z/REPORT.md` | 否 |
| [`validate_isolated_agentenv.py`](../scripts/validate_isolated_agentenv.py) | One temporary fixed-capacity AgentENV lifecycle check; current service stays untouched. | 是：`docs/COLLABORATOR_GUIDE.md` | 否 |
| [`validate_isolated_trenvx.py`](../scripts/validate_isolated_trenvx.py) | Temporary fixed-capacity TrEnv-X check; old service/data remain untouched. | 未检出 | 否 |
| [`validate_provider_segments.py`](../scripts/validate_provider_segments.py) | Check the offline segment model against saved one-read transitions only. | 是：`docs/records/PROVIDER_SEGMENT_MODEL.md` | 否 |
| [`validate_saved_query_array.py`](../scripts/validate_saved_query_array.py) | Compare runtime batch result reconstruction with captured code; no timing/VM. | 是：`docs/records/PROVIDER_RESULT_ARRAY.md` | 否 |
| [`validate_snapshot_bpf_batch.py`](../scripts/validate_snapshot_bpf_batch.py) | Validate the batch reader using one new, unpinned HASH map; no probes or VM. | 是：`docs/records/PROVIDER_BPF_BATCH_VALIDATION.md` | 否 |

## 离线分析

| 文件名 | 用途 | 报告引用（首个路径） | 离线检查模块 |
|---|---|---|---|
| [`analyze-grpo-boundary-meminfo.sh`](../scripts/analyze-grpo-boundary-meminfo.sh) | 未写用途说明；见源码。 | 是：`results/grpo-meminfo-breakdown-20261102/REPORT.md` | 否 |
| [`analyze-grpo-boundary-vmstat.sh`](../scripts/analyze-grpo-boundary-vmstat.sh) | 未写用途说明；见源码。 | 是：`results/grpo-local-vmstat-breakdown-20261101/REPORT.md` | 否 |
| [`analyze-grpo-local-no-proxy.sh`](../scripts/analyze-grpo-local-no-proxy.sh) | 未写用途说明；见源码。 | 是：`results/prettier-grpo-local-no-proxy-breakdown-20261101/REPORT.md` | 否 |
| [`analyze-grpo-path-costs.sh`](../scripts/analyze-grpo-path-costs.sh) | 调用 analyze_grpo_path_costs.py。 | 是：`docs/records/GRPO_PATH_COST_BREAKDOWN.md` | 否 |
| [`analyze-light-monitor-overhead.sh`](../scripts/analyze-light-monitor-overhead.sh) | 调用 analyze_light_monitor_overhead.py。 | 是：`docs/records/LIGHT_MONITOR_OVERHEAD.md` | 否 |
| [`analyze_c4_cleanup.py`](../scripts/analyze_c4_cleanup.py) | Read saved C4 service/daemon logs; no live services, devices or workload reads. | 是：`results/c4-delete-offline-20261105/REPORT.md` | 否 |
| [`analyze_c4_parallel_costs.py`](../scripts/analyze_c4_parallel_costs.py) | Offline decomposition of the six saved C4 runs; no live system queries. | 是：`results/c4-parallel-costs-20261106/REPORT.md` | 否 |
| [`analyze_deployment_density.py`](../scripts/analyze_deployment_density.py) | Read saved density data: intercept identifiability, bounded clocks and budget endpoints. | 是：`results/deployment-density-analysis-20261102/REPORT.md` | 否 |
| [`analyze_exp1_monitor_variance.py`](../scripts/analyze_exp1_monitor_variance.py) | Offline decomposition of an Exp1 monitoring series; no sandbox access. | 未检出 | 否 |
| [`analyze_experiment_closure.py`](../scripts/analyze_experiment_closure.py) | Read saved cgroup rows around closure anomalies; never query live counters. | 未检出 | 否 |
| [`analyze_grpo_boundary_meminfo.py`](../scripts/analyze_grpo_boundary_meminfo.py) | Decompose saved separate/merged boundary-meminfo controls; no live operations. | 未检出 | 否 |
| [`analyze_grpo_boundary_vmstat.py`](../scripts/analyze_grpo_boundary_vmstat.py) | Decompose saved keep/skip boundary-vmstat controls; no live operations. | 未检出 | 否 |
| [`analyze_grpo_local_no_proxy.py`](../scripts/analyze_grpo_local_no_proxy.py) | Decompose the four saved local-input GRPO runs; no workload, service or page queries. | 未检出 | 否 |
| [`analyze_grpo_path_costs.py`](../scripts/analyze_grpo_path_costs.py) | Saved GRPO paths: causal exec/download matching, command totals and bounded gaps. | 是：`docs/records/GRPO_PATH_COST_BREAKDOWN.md` | 否 |
| [`analyze_host_density_offline.py`](../scripts/analyze_host_density_offline.py) | Read saved density results and file metadata; never invoke a workload or query pages. | 是：`docs/records/HOST_DENSITY_OFFLINE_ANALYSIS.md` | 否 |
| [`analyze_light_host_growth.py`](../scripts/analyze_light_host_growth.py) | Offline host-file growth decomposition from saved light rollout metadata. | 是：`docs/records/HOST_LIGHT_GROWTH_BREAKDOWN.md` | 否 |
| [`analyze_light_monitor_overhead.py`](../scripts/analyze_light_monitor_overhead.py) | Break down saved Prettier on/off timing; never starts a task or reads payloads. | 未检出 | 否 |
| [`analyze_pressure_delay.py`](../scripts/analyze_pressure_delay.py) | Saved four-condition timing/refault analysis only; no services or page queries. | 未检出 | 否 |
| [`analyze_schedule_cache_costs.py`](../scripts/analyze_schedule_cache_costs.py) | Analyze saved cache-layer timings only; no process/device or cache queries. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`analyze_schedule_layer_gaps.py`](../scripts/analyze_schedule_layer_gaps.py) | Analyze the two saved 2026-11-07 cache gaps; never query a live object. | 是：`results/schedule-layer-gaps-offline-20261107/REPORT.md` | 否 |
| [`assess_grpo_local_vmstat.py`](../scripts/assess_grpo_local_vmstat.py) | Offline assessment only: saved runner text, argument guards and result consumers. | 未检出 | 否 |
| [`audit_call_timing.py`](../scripts/audit_call_timing.py) | Offline verification of schema-2 calibration timing and output evidence. | 是：`docs/records/CLOSEOUT_STATUS.md` | 否 |
| [`audit_dynamic_file_cache_gap.py`](../scripts/audit_dynamic_file_cache_gap.py) | Recheck saved two-guest evidence without changing its original verdict. | 是：`docs/records/DYNAMIC_GUEST_FILE_CACHE.md` | 否 |
| [`audit_exp1_metrics.py`](../scripts/audit_exp1_metrics.py) | Audit existing Exp1 correctness and measured metrics without running sandboxes. | 是：`docs/records/ACCEPTANCE_REVIEW_20261001.md` | 否 |
| [`audit_exp1_monitor_calibration.py`](../scripts/audit_exp1_monitor_calibration.py) | Recompute calibration series from raw calls, outputs, samples and cleanup receipts. | 未检出 | 否 |
| [`audit_host_file_coverage.py`](../scripts/audit_host_file_coverage.py) | Classify saved host residency evidence offline; never open backing files or devices. | 是：`docs/STATUS.md` | 否 |
| [`audit_light_cache_identity.py`](../scripts/audit_light_cache_identity.py) | Read saved light-rollout identities and inventory missing page-level evidence. | 是：`results/light-cache-identity-audit-20261117/REPORT.md` | 否 |
| [`audit_live_child_tail.py`](../scripts/audit_live_child_tail.py) | Read saved collector boundaries without appending points or changing verdicts. | 未检出 | 否 |
| [`audit_lower_cache.py`](../scripts/audit_lower_cache.py) | Recount saved raw-layer residency independently of online array accounting. | 是：`docs/records/CACHE_RESIDENCY_FOLLOWUP.md` | 否 |
| [`audit_prettier6604_official.py`](../scripts/audit_prettier6604_official.py) | Audit saved official test output without running tools or changing raw data. | 是：`docs/USAGE.md` | 否 |
| [`audit_provider_get_data.py`](../scripts/audit_provider_get_data.py) | Audit saved GET_DATA protocol traces and independently attribute buffer bytes. | 是：`docs/records/PROVIDER_GET_DATA_VALIDATION.md` | 否 |
| [`audit_provider_segments.py`](../scripts/audit_provider_segments.py) | Independently mark guest bytes for saved segment records; no live access. | 是：`docs/records/PROVIDER_SEGMENTS_VALIDATION.md` | 否 |
| [`audit_provider_slot_calibration.py`](../scripts/audit_provider_slot_calibration.py) | Audit the observed no-stable-window boundary without rerunning any guest. | 是：`docs/records/PROVIDER_SLOT_CALIBRATION.md` | 否 |
| [`audit_schedule_cache_exclusions.py`](../scripts/audit_schedule_cache_exclusions.py) | Read saved schedule evidence only; never query proc, devices, caches or services. | 是：`results/schedule-mincore-exclusions-offline-20261107/REPORT.md` | 否 |
| [`audit_snapshot_cache.py`](../scripts/audit_snapshot_cache.py) | Independently recount snapshot/VMM PFN sets and check the calibration stages. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`audit_snapshot_siblings.py`](../scripts/audit_snapshot_siblings.py) | Recompute archived known-page and process checks after both VMs are deleted. | 是：`docs/records/SNAPSHOT_SIBLING_CALIBRATION.md` | 否 |
| [`audit_trenvx_dax.py`](../scripts/audit_trenvx_dax.py) | Offline known-file PFN audit for the network-free DAX fixture. | 是：`docs/records/TRENVX_DAX_PRIMITIVES.md` | 否 |
| [`audit_vm_pfn.py`](../scripts/audit_vm_pfn.py) | Recompute one VM PFN smoke from archived inputs; never access live processes. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`audit_xarray6992_failure.py`](../scripts/audit_xarray6992_failure.py) | Read-only audit of an incomplete Xarray replay; never changes FAIL to PASS. | 是：`docs/USAGE.md` | 否 |
| [`check_prettier14400_light_inputs.py`](../scripts/check_prettier14400_light_inputs.py) | Offline input check for adding the original Exp1 task to light host sampling. | 未检出 | 否 |
| [`guest_cache_state.py`](../scripts/guest_cache_state.py) | Offline guest cache gauges and selected reclaim counters; no live reads. | 未检出 | 否 |
| [`host_backing_pfns.py`](../scripts/host_backing_pfns.py) | Attach one saved ordinary-file PFN query to backing objects; offline only. | 是：`docs/records/CACHE_PAGE_ATTRIBUTION_SCHEME.md` | 否 |
| [`live_cache_metadata.py`](../scripts/live_cache_metadata.py) | One-page guest cache metadata and offline host-PFN accounting for a declared file. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`profile_saved_query_results.py`](../scripts/profile_saved_query_results.py) | Offline query preparation and recoverable result replay; no live BPF or VM. | 是：`docs/records/PROVIDER_QUERY_REPLAY.md` | 否 |
| [`provider_segment_model.py`](../scripts/provider_segment_model.py) | Offline reference model only: no live buffers, shared mappings, or services. | 是：`docs/records/PROVIDER_SEGMENT_MODEL.md` | 否 |
| [`recheck_file_lru.py`](../scripts/recheck_file_lru.py) | Offline intersection of guest type checks and archived host mappings. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`replay_closure_segments.py`](../scripts/replay_closure_segments.py) | Recheck saved segments_v2 records as v3; no live queries or workloads. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`replay_django_closure.py`](../scripts/replay_django_closure.py) | Recheck saved Django cgroup measurements; no live queries or workloads. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`replay_experiment_memory_scope.py`](../scripts/replay_experiment_memory_scope.py) | Offline replay of saved parent/direct-child counters; no live cgroup access. | 是：`results/experiment-memory-scope-20261110/REPORT.md` | 否 |
| [`replay_trenvx_exp1.py`](../scripts/replay_trenvx_exp1.py) | Frozen Exp1 replay on the isolated service, reusing the existing runner. | 是：`docs/records/TRENVX_EXP1.md` | 否 |
| [`review_guest_source_index.py`](../scripts/review_guest_source_index.py) | Explain saved raw-layer offsets for stable unknown guest pages, offline only. | 是：`docs/records/GUEST_SOURCE_INDEX.md` | 否 |

## 报告生成

| 文件名 | 用途 | 报告引用（首个路径） | 离线检查模块 |
|---|---|---|---|
| [`plot_eight_task_schedules.py`](../scripts/plot_eight_task_schedules.py) | 只读现有八任务索引，生成三调度的中位数、完整范围和逐次点对照图。 | 是：`results/eight-task-schedule-plots-20261110/REPORT.md` | 否 |
| [`plot_guest_cache_start.py`](../scripts/plot_guest_cache_start.py) | Plot saved initial-cache comparison results; never query a live guest. | 是：`docs/records/GUEST_CACHE_START.md` | 否 |
| [`report-grpo-create-setup-repeats.sh`](../scripts/report-grpo-create-setup-repeats.sh) | 调用 report_grpo_create_setup_repeats.py。 | 是：`docs/STATUS.md` | 否 |
| [`report-grpo-light-repeats.sh`](../scripts/report-grpo-light-repeats.sh) | 调用 report_grpo_light_repeats.py。 | 是：`docs/records/GRPO_LIGHT_REPEATS.md` | 否 |
| [`report-host-copy-summary.sh`](../scripts/report-host-copy-summary.sh) | 调用 report_host_copy_summary.py。 | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`report-host-current-tasks.sh`](../scripts/report-host-current-tasks.sh) | 调用 report_host_current_tasks.py。 | 是：`docs/USAGE.md` | 否 |
| [`report-host-independent-pair.sh`](../scripts/report-host-independent-pair.sh) | 调用 run_host_independent_pair.py。 | 是：`docs/STATUS.md` | 否 |
| [`report_agentenv_live_cache.py`](../scripts/report_agentenv_live_cache.py) | Recompute the no-pause declared-file cache pairing from saved metadata and PFNs. | 是：`docs/USAGE.md` | 否 |
| [`report_c4_call_timing.py`](../scripts/report_c4_call_timing.py) | Read the completed C4 timing pair; preserve old windows and report new phases separately. | 是：`docs/records/EXTERNAL_CALL_TIMING.md` | 否 |
| [`report_c4_parallel_repeats.py`](../scripts/report_c4_parallel_repeats.py) | Report the explicit six-run C4 two-guest sampling comparison, offline. | 是：`docs/records/C4_PARALLEL_SAMPLING_PAIR.md` | 否 |
| [`report_c4_pss_interval_pair.py`](../scripts/report_c4_pss_interval_pair.py) | Analyze the saved C4 1s/2s pair without querying live processes or pages. | 是：`docs/records/VMM_PSS_INTERVAL.md` | 否 |
| [`report_c4_sampling_controls.py`](../scripts/report_c4_sampling_controls.py) | Publish saved external-task sampling-pair timings and measured curves; no live queries. | 是：`docs/records/EXTERNAL_C4_SAMPLING_CONTROLS.md` | 否 |
| [`report_cache_capacity_initial_gap.py`](../scripts/report_cache_capacity_initial_gap.py) | Locate the saved 64/128 MiB initial-cache divergence, without live interfaces. | 是：`docs/records/CACHE_CAPACITY_INITIAL_GAP.md` | 否 |
| [`report_cache_capacity_same_snapshot.py`](../scripts/report_cache_capacity_same_snapshot.py) | Offline 64/128 MiB comparison from one actual retained checkpoint. | 是：`docs/records/CACHE_CAPACITY_PARENT_DAMON.md` | 否 |
| [`report_cache_session_table.py`](../scripts/report_cache_session_table.py) | Saved session tables only; no live services, proc reads or new measurements. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`report_cache_unknown.py`](../scripts/report_cache_unknown.py) | Partition saved guest-page uncertainty without contacting a running guest. | 是：`docs/records/CACHE_RESIDENCY_FOLLOWUP.md` | 否 |
| [`report_damon_control_followup.py`](../scripts/report_damon_control_followup.py) | Audit up to three mirrored DAMON batches; export only derived diagnostic data. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_damon_observation.py`](../scripts/report_damon_observation.py) | Offline alignment of guest Cached and read-only DAMON counters. | 是：`docs/records/PRETTIER_DAMON_OBSERVATION.md` | 否 |
| [`report_directory_profile.py`](../scripts/report_directory_profile.py) | Recheck raw fixture output and recompute the diagnostic overhead gate offline. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_dynamic_file_cache.py`](../scripts/report_dynamic_file_cache.py) | Offline join of named-file sidecars and existing live guest/host page evidence. | 是：`docs/records/DYNAMIC_GUEST_FILE_CACHE.md` | 否 |
| [`report_dynamic_file_calibration.py`](../scripts/report_dynamic_file_calibration.py) | Check one declared file through write/eviction/reread, not immutable PFNs. | 是：`results/dynamic-two-child-cache-20261115T141807Z/REPORT.md` | 否 |
| [`report_dynamic_two_child_cache.py`](../scripts/report_dynamic_two_child_cache.py) | Current-file evidence for two private guests; old fixed-PFN checks stay intact. | 是：`results/dynamic-two-child-cache-20261115T141807Z/REPORT.md` | 否 |
| [`report_eight_task_repeats.py`](../scripts/report_eight_task_repeats.py) | Audit saved eight-task records and report same-profile repeats; no live queries. | 未检出 | 否 |
| [`report_eight_task_schedules.py`](../scripts/report_eight_task_schedules.py) | 只读汇总已完成的八任务三调度记录，不访问运行中的服务或内存。 | 是：`results/eight-task-schedules-20261110/REPORT.md` | 否 |
| [`report_eight_task_variation.py`](../scripts/report_eight_task_variation.py) | Explain three observed variations from saved records only; no live queries. | 是：`docs/STATUS.md` | 否 |
| [`report_exp1_checkpoint.py`](../scripts/report_exp1_checkpoint.py) | Rebuild the checkpoint run's phase and memory summary from local raw data. | 是：`docs/records/PLATFORM_HANDOFF.md` | 否 |
| [`report_exp1_cpu_variance.py`](../scripts/report_exp1_cpu_variance.py) | Offline CPU diagnostic summary; no performance acceptance or causal correction. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_exp1_monitor_balanced.py`](../scripts/report_exp1_monitor_balanced.py) | Recalculate balanced full-trajectory contrasts from stored per-run timings. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_exp2.py`](../scripts/report_exp2.py) | Recompute Exp2 correctness, transition timing and default runtime curves. | 是：`docs/USAGE.md` | 否 |
| [`report_experiment_schedule.py`](../scripts/report_experiment_schedule.py) | Saved dedicated-slice schedule measurements; legacy Docker fields stay intact. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`report_file_inventory.py`](../scripts/report_file_inventory.py) | Offline audit of visible-file proofs and paused exact-kernel cache exports. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`report_file_origins.py`](../scripts/report_file_origins.py) | Offline declared-file source evidence and legacy named-page recheck. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`report_fixed_frequency_monitor.py`](../scripts/report_fixed_frequency_monitor.py) | Audit and recompute fixed-frequency monitoring smoke and one balanced group. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_git_host_wait_calibration.py`](../scripts/report_git_host_wait_calibration.py) | Recompute the eight-phase Git probe/timing calibration without running a VM. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_git_step_diagnostic.py`](../scripts/report_git_step_diagnostic.py) | Recompute Git command regions and guest counters for frozen step 025. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_git_syscalls.py`](../scripts/report_git_syscalls.py) | Audit syscall logs while retaining their observer-effect and overlap limits. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_grpo_create_setup_repeats.py`](../scripts/report_grpo_create_setup_repeats.py) | Three saved create-all-before-setup GRPO pairs; no service or guest operations. | 未检出 | 否 |
| [`report_grpo_light_repeats.py`](../scripts/report_grpo_light_repeats.py) | Summarize the three agreed GRPO sampling pairs from saved results only. | 未检出 | 否 |
| [`report_grpo_local_no_proxy_controls.py`](../scripts/report_grpo_local_no_proxy_controls.py) | Publish saved fixed GRPO controls and curves; no service or residency queries. | 是：`docs/records/GRPO_BOUNDARY_MEMINFO_INTEGRATION.md` | 否 |
| [`report_guest_cache_capacity.py`](../scripts/report_guest_cache_capacity.py) | Recount one saved two-target guest cache-control validation offline. | 是：`docs/records/CACHE_CAPACITY_CONTROL.md` | 否 |
| [`report_guest_cache_capacity_task.py`](../scripts/report_guest_cache_capacity_task.py) | Compare two saved real-task runs under 128/64 MiB continuous targets. | 是：`docs/records/CACHE_CAPACITY_CONTROL.md` | 否 |
| [`report_guest_cache_metadata.py`](../scripts/report_guest_cache_metadata.py) | Offline whole-guest logical cache and confirmed host residency report; no live access. | 是：`docs/USAGE.md` | 否 |
| [`report_guest_cache_start.py`](../scripts/report_guest_cache_start.py) | Report the four initial guest-cache interventions from saved outputs only. | 是：`docs/records/CACHE_CONTROL_SUMMARY.md` | 否 |
| [`report_guest_collector_calibration.py`](../scripts/report_guest_collector_calibration.py) | Offline fixed-work collector evidence; descriptive single-VM contrasts only. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_guest_metrics_comparison.py`](../scripts/report_guest_metrics_comparison.py) | Recheck matched guest/host collector runs; no invented acceptance threshold. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_guest_perf_diagnostics.py`](../scripts/report_guest_perf_diagnostics.py) | Recompute instruction-loop calibration and settled Exp1 diagnostic counters. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_guest_unconfirmed.py`](../scripts/report_guest_unconfirmed.py) | Partition saved after-sample guest identities, including provider coverage. | 是：`docs/records/GUEST_UNCONFIRMED_CROSS.md` | 否 |
| [`report_host_backing_split.py`](../scripts/report_host_backing_split.py) | Split saved host backing references; no live host, device or payload queries. | 是：`docs/records/DYNAMIC_GUEST_FILE_CACHE.md` | 否 |
| [`report_host_copy_summary.py`](../scripts/report_host_copy_summary.py) | Summarize accepted GRPO/BPO file-copy controls from saved JSON only. | 未检出 | 否 |
| [`report_host_current_tasks.py`](../scripts/report_host_current_tasks.py) | Compare saved host-current coverage and configuration; no live queries. | 未检出 | 否 |
| [`report_host_density.py`](../scripts/report_host_density.py) | Offline final report for the exact twelve completed density runs. | 未检出 | 否 |
| [`report_host_file.py`](../scripts/report_host_file.py) | Offline host memory accounting report; legacy file-only extrapolation. | 是：`docs/records/HOST_CURRENT_PRIMARY.md` | 否 |
| [`report_host_grpo_cold_repeats.py`](../scripts/report_host_grpo_cold_repeats.py) | Read saved cold GRPO results: two new pairs plus the validated first pair. | 是：`docs/records/HOST_GRPO_COLD_REPEATS.md` | 否 |
| [`report_host_pressure.py`](../scripts/report_host_pressure.py) | Offline four-condition pressure report; current and selected-file residency stay separate. | 未检出 | 否 |
| [`report_host_shared_repeats.py`](../scripts/report_host_shared_repeats.py) | Aggregate saved file-focused runs only; never starts services or cache queries. | 是：`docs/records/HOST_SHARED_FILE_REPEATS.md` | 否 |
| [`report_initial_git_index.py`](../scripts/report_initial_git_index.py) | Audit saved index intervention results without starting sandboxes. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_kernel_acceptance.py`](../scripts/report_kernel_acceptance.py) | Join independently audited final pairs, targeted checks and valid history. | 是：`docs/records/ACCEPTANCE_REVIEW_20261001.md` | 否 |
| [`report_light_memory_timing.py`](../scripts/report_light_memory_timing.py) | Read saved cgroup series; retain actual read windows, never interpolate PSS. | 是：`results/light-memory-scope-offline-20261117T073001Z/REPORT.md` | 否 |
| [`report_light_rollout_alignment.py`](../scripts/report_light_rollout_alignment.py) | Offline timeline for saved light BPO rounds. | 是：`results/light-bpo-alignment-20261117-final/REPORT.md` | 否 |
| [`report_live_cache_costs.py`](../scripts/report_live_cache_costs.py) | Summarize recorded host stage timings; saved metadata only, no live access. | 是：`docs/records/PROVIDER_STAGE_COST.md` | 否 |
| [`report_live_child_calibration.py`](../scripts/report_live_child_calibration.py) | Offline report of the single running child-VMM calibration, including unknowns. | 是：`docs/records/LIVE_CACHE_CHILD_SCOPE.md` | 否 |
| [`report_live_task_cache.py`](../scripts/report_live_task_cache.py) | Recount paired cache raw data during a frozen task; no live guest access. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`report_memory_metrics.py`](../scripts/report_memory_metrics.py) | Offline memory composition and phase report; creates a new output directory. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_monitor_damon_followup.py`](../scripts/report_monitor_damon_followup.py) | Offline summary of original-runner monitoring smoke and balanced groups. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_named_file_metrics.py`](../scripts/report_named_file_metrics.py) | Recount named-file evidence without VM launches or exposing raw addresses. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`report_new_sampling_summary.py`](../scripts/report_new_sampling_summary.py) | Offline summary of the saved November 5 collection runs; no live queries. | 是：`results/new-sampling-summary-20261106/REPORT.md` | 否 |
| [`report_owned_kvm_fixture.py`](../scripts/report_owned_kvm_fixture.py) | Recompute owned KVM counters on a private, verified cold-file fixture. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_paused_cache_boundaries.py`](../scripts/report_paused_cache_boundaries.py) | Offline recheck of the two short paused boundaries; no live API operations. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`report_persistent_acceptance.py`](../scripts/report_persistent_acceptance.py) | Recompute a public summary of the persistent-sampling acceptance evidence. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_persistent_metrics.py`](../scripts/report_persistent_metrics.py) | Read-only replay, sampler and timing audit of the persistent collector study. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_pressure_extension.py`](../scripts/report_pressure_extension.py) | Saved N=4/7 pressure curve and N=10 repeats; original data remain separate. | 未检出 | 否 |
| [`report_prettier6604.py`](../scripts/report_prettier6604.py) | Read-only audit of one frozen backbone; write into a new report directory. | 是：`docs/USAGE.md` | 否 |
| [`report_prettier6604_grpo.py`](../scripts/report_prettier6604_grpo.py) | Audit corrected GRPO/BPO/TVCache raw data and write a new offline report. | 是：`docs/USAGE.md` | 否 |
| [`report_private_cache_breakdown.py`](../scripts/report_private_cache_breakdown.py) | Read saved private-guest cache, PSS and memcg data; never query a live host. | 是：`docs/records/DYNAMIC_GUEST_FILE_CACHE.md` | 否 |
| [`report_provider_initial_pages.py`](../scripts/report_provider_initial_pages.py) | Classify saved untouched buffer pages; reads metadata only, never payloads. | 是：`docs/records/PROVIDER_BUFFER_INITIALIZATION.md` | 否 |
| [`report_provider_offset_candidates.py`](../scripts/report_provider_offset_candidates.py) | Reverse saved buffer sources into guest cache membership; metadata only. | 是：`docs/records/PROVIDER_OFFSET_CANDIDATES.md` | 否 |
| [`report_provider_pair_timing.py`](../scripts/report_provider_pair_timing.py) | Compare one cache-sampling off/on real Prettier pair from saved metadata. | 是：`docs/records/PROVIDER_PAIR_TIMING.md` | 否 |
| [`report_provider_refills.py`](../scripts/report_provider_refills.py) | Explain changed saved segments using source offsets and request counters only. | 是：`docs/records/PROVIDER_REFILL_ANALYSIS.md` | 否 |
| [`report_provider_segment_unknown.py`](../scripts/report_provider_segment_unknown.py) | Classify saved segment-era unknown PFNs; no live or payload reads. | 是：`docs/records/PROVIDER_ACCOUNTING_OPTIMIZED.md` | 否 |
| [`report_provider_tail.py`](../scripts/report_provider_tail.py) | Prove adjacent saved buffer-prefix continuity; never reads live data or payloads. | 是：`docs/records/PROVIDER_TAIL_CONTINUITY.md` | 否 |
| [`report_provider_unknown.py`](../scripts/report_provider_unknown.py) | Classify saved whole-buffer residency; never contacts a guest or reads payloads. | 是：`docs/records/PROVIDER_BUFFER_UNKNOWN.md` | 否 |
| [`report_python_cache_baseline.py`](../scripts/report_python_cache_baseline.py) | Read completed no-reclaim Python baselines and select task-window samples. | 是：`docs/records/PYTHON_CACHE_BASELINES.md` | 否 |
| [`report_python_cache_repeats.py`](../scripts/report_python_cache_repeats.py) | Summarize the fixed six within-round cache comparisons; no task execution. | 未检出 | 否 |
| [`report_python_cache_targets.py`](../scripts/report_python_cache_targets.py) | Compare four completed Python target runs with the saved no-reclaim baselines. | 是：`docs/records/PYTHON_CACHE_TARGETS.md` | 否 |
| [`report_python_schedule_matrix.py`](../scripts/report_python_schedule_matrix.py) | Read saved Python seven-role results only; do not query live resources. | 未检出 | 否 |
| [`report_rollout_cache_gaps.py`](../scripts/report_rollout_cache_gaps.py) | Offline partition of saved restored-cache gaps and cross-session windows. | 是：`results/rollout-cache-gap-analysis-20261117/REPORT.md` | 否 |
| [`report_runner_phase_exp1.py`](../scripts/report_runner_phase_exp1.py) | Recompute the calibrated runner-phase smoke and four-replay comparison offline. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_sandbox_performance.py`](../scripts/report_sandbox_performance.py) | Separate guest CPU/block I/O from owned host VMM CPU/process I/O/residency. | 未检出 | 否 |
| [`report_sandbox_runtime.py`](../scripts/report_sandbox_runtime.py) | Default per-sandbox logical memory curves; historical segment data remain supported. | 是：`docs/USAGE.md` | 否 |
| [`report_schedule_cache_layers.py`](../scripts/report_schedule_cache_layers.py) | Report one saved seven-role cache-layer run; never open live cache objects. | 是：`docs/records/HOST_METRICS_GUIDE.md` | 否 |
| [`report_schedule_expanded_files.py`](../scripts/report_schedule_expanded_files.py) | Report saved endpoint coverage only; never open backings or query live services. | 未检出 | 否 |
| [`report_schedule_inventory.py`](../scripts/report_schedule_inventory.py) | Inventory saved schedule metrics; no live process, cache, or service queries. | 是：`docs/STATUS.md` | 否 |
| [`report_schedule_layer_repeats.py`](../scripts/report_schedule_layer_repeats.py) | Report nine saved layer-enabled schedule runs; no live object queries. | 是：`docs/records/SCHEDULE_MINCORE_COVERAGE.md` | 否 |
| [`report_schedule_metrics_offline.py`](../scripts/report_schedule_metrics_offline.py) | Normalize the saved three-schedule smoke results without live queries. | 是：`results/schedule-metrics-offline-20261105/REPORT.md` | 否 |
| [`report_schedule_repeats.py`](../scripts/report_schedule_repeats.py) | Report nine new schedule runs using saved data, retaining the established scope. | 是：`docs/records/SCHEDULE_METRICS.md` | 否 |
| [`report_shared_task_cache.py`](../scripts/report_shared_task_cache.py) | Offline comparison of successful common-prefix runs; preserve failed runs. | 未检出 | 否 |
| [`report_slice_task_summary.py`](../scripts/report_slice_task_summary.py) | Summarize only saved dedicated-slice records; never contact a live service. | 是：`results/slice-task-summary-20261112T102920Z/REPORT.md` | 否 |
| [`report_snapshot_cache_pair.py`](../scripts/report_snapshot_cache_pair.py) | Recount two restored guests and deduplicate only overlapping sample windows. | 是：`docs/records/CACHE_RESIDENCY_FOLLOWUP.md` | 否 |
| [`report_sphinx_command_diagnostic.py`](../scripts/report_sphinx_command_diagnostic.py) | Audit short command diagnostics and export CPU/time evidence without raw logs. | 是：`docs/USAGE.md` | 否 |
| [`report_sphinx_find_diagnostic.py`](../scripts/report_sphinx_find_diagnostic.py) | Audit an isolated find diagnosis; never award full-trajectory acceptance. | 是：`docs/USAGE.md` | 否 |
| [`report_task_metrics.py`](../scripts/report_task_metrics.py) | Recount short task cache calibration, sampling and costs without live access. | 是：`docs/USAGE.md` | 否 |
| [`report_task_overview.py`](../scripts/report_task_overview.py) | Three task metrics from saved logs: tool latency, guest memory and Cached. | 是：`docs/records/GRPO_BOUNDARY_MEMINFO_OFFLINE.md` | 否 |
| [`report_trenvx_checkpoint_monitoring.py`](../scripts/report_trenvx_checkpoint_monitoring.py) | Public metrics from one audited file-state restore; old results are read-only. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_trenvx_combined_controls.py`](../scripts/report_trenvx_combined_controls.py) | Audited, sanitized summary of the five matched monitoring-control pairs. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_trenvx_diagnostics.py`](../scripts/report_trenvx_diagnostics.py) | Generate an offline report from opt-in TrEnv-X timing and memory records. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_trenvx_fixed_identity.py`](../scripts/report_trenvx_fixed_identity.py) | Offline fixed-identity smoke/ABBA evidence; no acceptance threshold or extrapolation. | 未检出 | 否 |
| [`report_trenvx_git_identity.py`](../scripts/report_trenvx_git_identity.py) | Offline audit of the command-scoped identity probe, with public DNS evidence. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_trenvx_git_wait.py`](../scripts/report_trenvx_git_wait.py) | Offline recount of native Git timers and observed waits; excludes failed identity inference. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_trenvx_monitor_groups.py`](../scripts/report_trenvx_monitor_groups.py) | Audit independent, unchanged TrEnv-X balanced groups without pooling old pairs. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_trenvx_off_controls.py`](../scripts/report_trenvx_off_controls.py) | Offline, blocked label-permutation sensitivity for the three identical off controls. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_trenvx_persistent_comparison.py`](../scripts/report_trenvx_persistent_comparison.py) | Recount persistent sampler runs and export scoped, address-free evidence. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_trenvx_runner_phases.py`](../scripts/report_trenvx_runner_phases.py) | Recount four diagnostic replays and export public phase durations. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`report_trenvx_upper_physical.py`](../scripts/report_trenvx_upper_physical.py) | Audit an existing upper-file run and write a public summary without addresses. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`report_two_child_cache.py`](../scripts/report_two_child_cache.py) | Saved-page analysis for two private VMMs, with no shared-page assumption. | 是：`docs/records/LIVE_CACHE_CHILD_SCOPE.md` | 否 |
| [`report_v1_closeout.py`](../scripts/report_v1_closeout.py) | Offline v1 acceptance audit; raw evidence stays local, no new experiments. | 是：`docs/records/ACCEPTANCE_REVIEW_20261001.md` | 否 |
| [`report_vmm_child_cgroup.py`](../scripts/report_vmm_child_cgroup.py) | Recover only saved counters from the one VMM-cgroup run; never query live pages. | 未检出 | 否 |
| [`report_vmm_mapping_gaps.py`](../scripts/report_vmm_mapping_gaps.py) | Audit saved VMM mapping coverage; never follow recorded proc/device paths. | 是：`docs/records/DYNAMIC_GUEST_FILE_CACHE.md` | 否 |
| [`report_vmm_special_split.py`](../scripts/report_vmm_special_split.py) | Split saved special mapping statistics; no /proc queries or RAM binary reads. | 是：`docs/records/DYNAMIC_GUEST_FILE_CACHE.md` | 否 |
| [`report_whole_analysis_controls.py`](../scripts/report_whole_analysis_controls.py) | Offline audit and sanitized memory/timing report for whole-analysis pairs. | 是：`docs/records/ACCEPTANCE_REVIEW_20261001.md` | 否 |
| [`report_xarray6992.py`](../scripts/report_xarray6992.py) | Recompute Xarray backbone correctness and metrics without starting any VM. | 是：`docs/USAGE.md` | 否 |
| [`summarize-local-no-proxy-pairs.sh`](../scripts/summarize-local-no-proxy-pairs.sh) | 调用 summarize_local_no_proxy_pairs.py。 | 是：`README.md` | 否 |
| [`summarize-local-no-proxy.sh`](../scripts/summarize-local-no-proxy.sh) | 调用 summarize_local_no_proxy.py。 | 是：`docs/release/LIGHT_MEASUREMENT.md` | 否 |
| [`summarize_local_no_proxy.py`](../scripts/summarize_local_no_proxy.py) | Summarize the three fixed 2026-10-31 saved runs; read-only, standard library only. | 未检出 | 否 |
| [`summarize_local_no_proxy_pairs.py`](../scripts/summarize_local_no_proxy_pairs.py) | Summarize three fixed saved paired batches, using public JSON/TSV only. | 未检出 | 否 |

## 监控与探针

| 文件名 | 用途 | 报告引用（首个路径） | 离线检查模块 |
|---|---|---|---|
| [`check_mincore_permissions.py`](../scripts/check_mincore_permissions.py) | 核对保存的lower P1权限，并用无数据页的独立稀疏文件验证内核隐藏行为。 | 是：`results/mincore-permission-guard-20261110/REPORT.md` | 否 |
| [`cold_start_sampling.py`](../scripts/cold_start_sampling.py) | Seven cold requests; only immediate sampler deployment differs, no task setup. | 是：`docs/records/COLD_START_METRICS_OFFLINE.md` | 否 |
| [`continue_monitor_damon_groups.py`](../scripts/continue_monitor_damon_groups.py) | Resume the five-group plan after its audited smoke and first group. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`continue_trenvx_monitor_groups.py`](../scripts/continue_trenvx_monitor_groups.py) | Continue the predeclared TrEnv-X groups without repeating completed data. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`exp1-process-probe.sh`](../scripts/exp1-process-probe.sh) | A running guest process distinguishes VM-state restore from file-only inheritance. | 未检出 | 否 |
| [`guest_checkpoint_probe.py`](../scripts/guest_checkpoint_probe.py) | State probe: anonymous random memory, open descriptor after unlink, and a live counter. | 未检出 | 否 |
| [`guest_closeout_probe.py`](../scripts/guest_closeout_probe.py) | Run only inside an owned diagnostic sandbox; no changes to shared services. | 未检出 | 否 |
| [`guest_live_cache_probe.py`](../scripts/guest_live_cache_probe.py) | Publish one owned file's cache PFNs while the guest continues to run. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`guest_memory_collector.py`](../scripts/guest_memory_collector.py) | One guest process samples meminfo/vmstat; never executes task actions. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`guest_named_file_probe.py`](../scripts/guest_named_file_probe.py) | Hold existing resident task-file pages for host inspection, without full-file pre-read. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`guest_whole_cache_probe.py`](../scripts/guest_whole_cache_probe.py) | Export all guest RAM page flags at two boundaries; output goes to tmpfs. | 未检出 | 否 |
| [`host_file_monitor.py`](../scripts/host_file_monitor.py) | Host cgroup file accounting, mapped PSS and non-faulting file residency checks. | 是：`docs/STATUS.md` | 是 |
| [`host_file_trace.py`](../scripts/host_file_trace.py) | Opt-in short-task file-cache lifecycle trace, outside the measured cgroup. | 是：`docs/records/HOST_FILE_AGGREGATE_DUAL.md` | 否 |
| [`host_sandbox_monitor.py`](../scripts/host_sandbox_monitor.py) | Read only an owned service's VMMs; bind sandbox identity through Firecracker MMDS. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`persistent_guest_sampling.py`](../scripts/persistent_guest_sampling.py) | Create an explicit runner variant; preserve all frozen action execution lines. | 未检出 | 否 |
| [`prettier6604_monitor_pairs.py`](../scripts/prettier6604_monitor_pairs.py) | Strict Prettier replay audit for matched monitoring runs; retain output differences. | 未检出 | 否 |
| [`private_delete_trace.py`](../scripts/private_delete_trace.py) | Opt-in deletion diagnostics on one actual private server binary and PID. | 是：`docs/records/C4_DELETE_TRACE.md` | 否 |
| [`probe-boundary-meminfo-timer.sh`](../scripts/probe-boundary-meminfo-timer.sh) | 未写用途说明；见源码。 | 是：`docs/records/GRPO_BOUNDARY_MEMINFO_TIMER_PROTOTYPE.md` | 否 |
| [`probe_agentenv_live_cache.py`](../scripts/probe_agentenv_live_cache.py) | One AgentENV VM: pair a declared guest file cache with host residency, no pause. | 是：`docs/STATUS.md` | 否 |
| [`probe_boundary_meminfo_timer.py`](../scripts/probe_boundary_meminfo_timer.py) | Two fixed local actions compare boundary memory methods; never starts a sandbox. | 是：`docs/records/GRPO_BOUNDARY_MEMINFO_TIMER_PROTOTYPE.md` | 否 |
| [`probe_guest_damon.py`](../scripts/probe_guest_damon.py) | Read DAMON settings/statistics in one owned VM; no parameter writes. | 未检出 | 否 |
| [`probe_guest_syscall_tools.py`](../scripts/probe_guest_syscall_tools.py) | Read-only tool/capability check in one newly created owned sandbox. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`probe_page_cache_metadata.py`](../scripts/probe_page_cache_metadata.py) | Calibrate an event-maintained page table on one owned host file, without VM pause. | 是：`docs/STATUS.md` | 否 |
| [`probe_storage_boundary.py`](../scripts/probe_storage_boundary.py) | Small owned-filesystem probe; never changes an existing service or filesystem. | 是：`docs/records/CLOSEOUT_STATUS.md` | 否 |
| [`profile_saved_mincore_residency.py`](../scripts/profile_saved_mincore_residency.py) | Compare residency dictionary construction offline; no mincore, BPF or VM. | 是：`docs/records/PROVIDER_MINCORE_RESIDENCY.md` | 否 |
| [`profile_saved_mincore_vectors.py`](../scripts/profile_saved_mincore_vectors.py) | Offline vector allocation comparison; saved offsets, synthetic bytes/PFNs only. | 是：`docs/records/PROVIDER_MINCORE_VECTOR.md` | 否 |
| [`review_saved_mincore_gap_two.py`](../scripts/review_saved_mincore_gap_two.py) | Compare gap-one/two request counts offline, without queries or payload reads. | 是：`docs/records/PROVIDER_MINCORE_GAP_TWO_REVIEW.md` | 否 |
| [`review_saved_mincore_ranges.py`](../scripts/review_saved_mincore_ranges.py) | Review saved mincore request ranges only; no live queries or payload reads. | 是：`docs/records/PROVIDER_MINCORE_GAP_TWO_REVIEW.md` | 否 |
| [`sandbox_runtime_monitor.py`](../scripts/sandbox_runtime_monitor.py) | Light guest sampling from tool readiness to cleanup; stop before snapshots. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`xarray6992_find_probe.py`](../scripts/xarray6992_find_probe.py) | Guest-only bounded diagnosis of find/proc errors and sampler process churn. | 未检出 | 否 |
| [`xarray6992_persistent_sampling.py`](../scripts/xarray6992_persistent_sampling.py) | Exp3 runner variant: one reaped sampler; frozen commands remain unchanged. | 未检出 | 否 |

## 平台与基础设施

| 文件名 | 用途 | 报告引用（首个路径） | 离线检查模块 |
|---|---|---|---|
| [`agentenv_cold_start.py`](../scripts/agentenv_cold_start.py) | Create on the owned loopback service with an explicit HTTP wait budget. | 是：`docs/records/GRPO_CREATE_SETUP_OFFLINE.md` | 是 |
| [`agentenv_whole_cache.py`](../scripts/agentenv_whole_cache.py) | AgentENV whole-cache adapter: actual RAM slots and digest-bound layer files. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`backup_isolated_failure.py`](../scripts/backup_isolated_failure.py) | Back up a stopped, detached failed fixture, without deleting the source. | 是：`docs/USAGE.md` | 否 |
| [`bpo_checkpoint_window.py`](../scripts/bpo_checkpoint_window.py) | One real BPO boundary: the source and both restored cohorts remain alive. | 未检出 | 否 |
| [`build-provider-get-data.sh`](../scripts/build-provider-get-data.sh) | Build only; no installation, services, or real-device tests. | 是：`docs/records/PROVIDER_GET_DATA_VALIDATION.md` | 否 |
| [`build-provider-slot-observer.sh`](../scripts/build-provider-slot-observer.sh) | Build only the opt-in diagnostic daemon; never install it into a live service. | 是：`docs/records/PROVIDER_SLOT_CALIBRATION.md` | 否 |
| [`build-rootfs-copy-daemon.sh`](../scripts/build-rootfs-copy-daemon.sh) | Offline build only. | 是：`docs/release/PREPARED_HOST.md` | 否 |
| [`build_agentenv_cache_kernel.py`](../scripts/build_agentenv_cache_kernel.py) | Build the pinned diagnostic guest kernel in an owned 8 GiB RAM filesystem. | 是：`docs/USAGE.md` | 否 |
| [`capacity_checkpoint_recovery.py`](../scripts/capacity_checkpoint_recovery.py) | Recover only the unfinished 128 MiB condition; preserve all failure evidence. | 未检出 | 否 |
| [`check-platform-offline.sh`](../scripts/check-platform-offline.sh) | Synthetic inputs and owned temporary processes only; no AgentENV service or VM. | 是：`docs/COLLABORATOR_GUIDE.md` | 否 |
| [`check-release-offline.sh`](../scripts/check-release-offline.sh) | Explicit non-VM subset. | 是：`RELEASE.md` | 否 |
| [`cython_schedule_proxy.py`](../scripts/cython_schedule_proxy.py) | Explicit Cython relay: one VMM-bound /32 rule per sandbox, outer-owned cleanup. | 是：`docs/records/CYTHON_SCHEDULE_MATRIX.md` | 是 |
| [`external_guest_proxy.py`](../scripts/external_guest_proxy.py) | Owned guest relay using the pinned upstream implementation and a temporary address. | 是：`docs/STATUS.md` | 否 |
| [`inspect_agentenv_storage.py`](../scripts/inspect_agentenv_storage.py) | Read storage identity for one owned cold sandbox, then delete only that sandbox. | 未检出 | 否 |
| [`isolated_storage.py`](../scripts/isolated_storage.py) | Owned, fully allocated ext4 fixture. | 是：`docs/records/HOST_PERSISTENT_INPUT_OFFLINE.md` | 否 |
| [`native_checkpoint_bundle.py`](../scripts/native_checkpoint_bundle.py) | Offline archive of a stopped native POSIX snapshot repository, never a rootfs-only image. | 是：`docs/USAGE.md` | 否 |
| [`paused_agentenv_boundary.py`](../scripts/paused_agentenv_boundary.py) | Pause one attested private VMM in place; prove heartbeat and RAM stability. | 未检出 | 否 |
| [`plan_trenvx_storage.py`](../scripts/plan_trenvx_storage.py) | Conservative retained-archive budget; read-only except the optional report. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`platform_management.py`](../scripts/platform_management.py) | Read-only deployment/resource queries and explicit local run retention. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`platform_tasks.py`](../scripts/platform_tasks.py) | Configuration dispatch to the existing prepared-host task controllers. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`prepare-agentenv-source.sh`](../scripts/prepare-agentenv-source.sh) | Prepare a new source checkout only; no install, service, device, or data changes. | 是：`docs/release/PREPARED_HOST.md` | 否 |
| [`prepare-django-oci.sh`](../scripts/prepare-django-oci.sh) | 调用 django_oci.py。 | 是：`docs/records/EXTERNAL_DJANGO_LOCAL_OCI.md` | 否 |
| [`prepare-release.sh`](../scripts/prepare-release.sh) | Copy a frozen allowlist only. | 是：`docs/COLLABORATOR_GUIDE.md` | 否 |
| [`prepare_exp1_clean_directory.py`](../scripts/prepare_exp1_clean_directory.py) | Build an empty-directory Exp1 reproduction bundle without old raw results or credentials. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`prepare_prettier6604_cache.py`](../scripts/prepare_prettier6604_cache.py) | Read a verified old backup in a private RAM filesystem; never modify it. | 是：`docs/USAGE.md` | 否 |
| [`prepare_prettier6604_rollouts.py`](../scripts/prepare_prettier6604_rollouts.py) | Audit seven frozen paths and export role-specific manifests without resampling. | 是：`docs/USAGE.md` | 否 |
| [`prepare_python_schedule_matrix.py`](../scripts/prepare_python_schedule_matrix.py) | Prepare Sphinx/Xarray schedule metadata offline; never start a service or guest. | 是：`docs/records/PYTHON_SCHEDULE_MATRIX.md` | 否 |
| [`prepare_release.py`](../scripts/prepare_release.py) | Copy the v0.1 publication allowlist into a new local directory. | 未检出 | 否 |
| [`prepare_sphinx7590.py`](../scripts/prepare_sphinx7590.py) | Freeze selected Sphinx tests and rebuild only the original sampled edits. | 是：`docs/USAGE.md` | 否 |
| [`prepare_xarray6992.py`](../scripts/prepare_xarray6992.py) | Build references from the three original frozen edits, without model/gold code. | 是：`docs/USAGE.md` | 否 |
| [`prepare_xarray6992_image.py`](../scripts/prepare_xarray6992_image.py) | Bounded OCI layer download, with range retries, before any VM creation. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`prettier_no_proxy.py`](../scripts/prettier_no_proxy.py) | Explicit pinned task local caches; no registry or proxy fallback. | 是：`docs/EXPERIMENT_PLAN.md` | 是 |
| [`rebuild_agentenv_source.py`](../scripts/rebuild_agentenv_source.py) | Rebuild an idle experiment source from verified dependencies; never restore old state. | 未检出 | 否 |
| [`recover_host_checkpoint_bundle.py`](../scripts/recover_host_checkpoint_bundle.py) | Read-only export of a successful host prefix after its final inventory failed. | 是：`docs/records/HOST_INDEPENDENT_PAIR.md` | 否 |
| [`recover_native_checkpoint_bundle.py`](../scripts/recover_native_checkpoint_bundle.py) | Export an already successful native checkpoint from its detached failed-export volume. | 是：`docs/USAGE.md` | 否 |
| [`remove_approved_isolated_volume.py`](../scripts/remove_approved_isolated_volume.py) | Remove only an explicitly approved, backed-up, detached failed volume. | 是：`docs/USAGE.md` | 否 |
| [`storage_lifecycle.py`](../scripts/storage_lifecycle.py) | Run-owned phase receipts and cooperative stop requests; no service operations. | 未检出 | 否 |
| [`storage_observer.py`](../scripts/storage_observer.py) | Opt-in asynchronous space/I/O observations; no clearing caches or controlling writers. | 未检出 | 否 |
| [`storage_supervisor.py`](../scripts/storage_supervisor.py) | Stop owned writers while allowing bounded resource/image disposal to finish. | 未检出 | 否 |
| [`test-storage-safety.sh`](../scripts/test-storage-safety.sh) | Small owned fixtures only: no VM, mounts, service operations, or old archive removal. | 是：`docs/USAGE.md` | 否 |
| [`use-platform.sh`](../scripts/use-platform.sh) | 调用 use_platform.py。 | 是：`docs/COLLABORATOR_GUIDE.md` | 否 |
| [`use_platform.py`](../scripts/use_platform.py) | Prepared-host Exp1 workflow: validate, replay/restore, then report in new directories. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`vmm_child_cgroup_check.py`](../scripts/vmm_child_cgroup_check.py) | Explicit one-run cgroup validation helpers; never enabled by default. | 是：`results/experiment-memory-scope-20261110/REPORT.md` | 否 |

## 其他

| 文件名 | 用途 | 报告引用（首个路径） | 离线检查模块 |
|---|---|---|---|
| [`archive_trenvx_run_data.py`](../scripts/archive_trenvx_run_data.py) | Archive one finished TrEnv-X run's private images before removing their source. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`assess-grpo-boundary-meminfo.sh`](../scripts/assess-grpo-boundary-meminfo.sh) | 未写用途说明；见源码。 | 是：`docs/records/GRPO_BOUNDARY_MEMINFO_OFFLINE.md` | 否 |
| [`assess-grpo-local-vmstat.sh`](../scripts/assess-grpo-local-vmstat.sh) | 未写用途说明；见源码。 | 是：`docs/records/GRPO_LOCAL_BOUNDARY_VMSTAT_OFFLINE.md` | 否 |
| [`assess_grpo_boundary_meminfo.py`](../scripts/assess_grpo_boundary_meminfo.py) | Read saved GRPO boundary/periodic memory records; do not run guests or change sampling. | 是：`docs/records/GRPO_BOUNDARY_MEMINFO_OFFLINE.md` | 否 |
| [`c4_density_input.py`](../scripts/c4_density_input.py) | Pinned C4 OCI metadata and a local-only private regctl entrypoint. | 未检出 | 是 |
| [`c4_schedule_inputs.py`](../scripts/c4_schedule_inputs.py) | Fixed C4 original scripts and payloads for approved seven-instance prefix reuse. | 未检出 | 否 |
| [`cache_round_clock.py`](../scripts/cache_round_clock.py) | Shared monotonic schedule, not an atomic snapshot or barrier. | 是：`HANDOFF.md` | 否 |
| [`cached_file_inventory.py`](../scripts/cached_file_inventory.py) | Join streamed visible-file page proofs to one attested, paused AgentENV VM. | 未检出 | 否 |
| [`check-file-origins.sh`](../scripts/check-file-origins.sh) | 未写用途说明；见源码。 | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`check-prettier14400-light-inputs.sh`](../scripts/check-prettier14400-light-inputs.sh) | 调用 check_prettier14400_light_inputs.py。 | 是：`docs/records/HOST_PRETTIER14400_INPUTS.md` | 否 |
| [`check_file_origins.py`](../scripts/check_file_origins.py) | Short real OverlayFS origin fixture in a private host mount namespace. | 未检出 | 否 |
| [`check_file_physical_environment.py`](../scripts/check_file_physical_environment.py) | Read-only preflight; never launches a VM or changes permissions/services. | 是：`docs/records/ACCEPTANCE_REVIEW_20261001.md` | 否 |
| [`check_layer_fidelity.py`](../scripts/check_layer_fidelity.py) | Exercise the senior layer sealer in a private mount namespace, owned images only. | 未检出 | 否 |
| [`check_online_ch_upper.py`](../scripts/check_online_ch_upper.py) | Check live CH virtio-blk capture on an owned Btrfs image, without shared services. | 是：`docs/records/QUIESCED_UPPER_PROTOCOL.md` | 否 |
| [`check_online_upper.py`](../scripts/check_online_upper.py) | Test copying a mounted ext4 upper via the controller's Btrfs reflink path. | 未检出 | 否 |
| [`check_sealed_guest.py`](../scripts/check_sealed_guest.py) | Boot the actual two sealed layers on the pinned CH guest and compare visible state. | 未检出 | 否 |
| [`closeout_exp1.py`](../scripts/closeout_exp1.py) | Bounded Exp1 acceptance diagnostics, separate from performance experiments. | 未检出 | 否 |
| [`cold_start_metrics.py`](../scripts/cold_start_metrics.py) | Two owned-service metric snapshots, outside the seven cold request intervals. | 是：`docs/records/COLD_START_METRICS_VALIDATION.md` | 否 |
| [`collect_host_density.py`](../scripts/collect_host_density.py) | Publish completed density members and curves, without final batch acceptance or fits. | 是：`docs/records/HOST_DENSITY_IMPLEMENTATION.md` | 否 |
| [`collect_snapshot_child.py`](../scripts/collect_snapshot_child.py) | One owned sampler process per child, keeping BPF query maps independent. | 未检出 | 否 |
| [`cpu_frequency_lease.py`](../scripts/cpu_frequency_lease.py) | Four authorized CPU policies: durable backup and independent bounded recovery. | 未检出 | 否 |
| [`cross_vm_guest_worker.py`](../scripts/cross_vm_guest_worker.py) | Persistent guest file mapping and command protocol for snapshot siblings. | 未检出 | 否 |
| [`cython_schedule_inputs.py`](../scripts/cython_schedule_inputs.py) | Pinned Cython: seven identical original paths with 60/75-step checkpoints. | 是：`docs/records/CYTHON_SCHEDULE_MATRIX.md` | 否 |
| [`diagnose-ext4-journal.sh`](../scripts/diagnose-ext4-journal.sh) | Only inactive diagnostic copies; no VM or original image repair. | 是：`docs/STATUS.md` | 否 |
| [`diagnose_dax_restore.py`](../scripts/diagnose_dax_restore.py) | Small isolated boot/restore comparison; records classifications, not memory benefit. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`diagnose_exp1_cpu_variance.py`](../scripts/diagnose_exp1_cpu_variance.py) | Diagnostic-only full replays: guest CPU times and identity-checked host vCPU samples. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`diagnose_ext4_journal.py`](../scripts/diagnose_ext4_journal.py) | Compare readonly ext4 lookup before/after journal-only replay on a new copy. | 未检出 | 否 |
| [`diagnose_initial_git_index.py`](../scripts/diagnose_initial_git_index.py) | Inspect and switch Git index snapshots in two owned guests; no trajectory replay. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`diagnose_model_api.py`](../scripts/diagnose_model_api.py) | Bounded host-only requests. | 是：`docs/USAGE.md` | 否 |
| [`diagnose_sphinx_pipe.py`](../scripts/diagnose_sphinx_pipe.py) | Read archived Sphinx inputs and demonstrate grep/head exit differences locally. | 是：`docs/records/ACCEPTANCE_REVIEW_20261001.md` | 否 |
| [`django_oci.py`](../scripts/django_oci.py) | Pinned Django disk OCI input: separate bounded download, native conversion unchanged. | 是：`docs/records/EXTERNAL_DJANGO_LOCAL_OCI.md` | 否 |
| [`django_schedule_inputs.py`](../scripts/django_schedule_inputs.py) | Pinned Django original-path prefix reuse; explicitly not native seven branches. | 未检出 | 否 |
| [`exp1_inputs.py`](../scripts/exp1_inputs.py) | Validate frozen Exp1 inputs and compare the checkpoint's restored progress. | 是：`docs/records/HOST_PRETTIER14400_INPUTS.md` | 否 |
| [`exp1_light.py`](../scripts/exp1_light.py) | Explicit light variant of the original Exp1; old task inputs stay unchanged. | 未检出 | 否 |
| [`exp1_official_task.py`](../scripts/exp1_official_task.py) | Pinned SWE-PolyBench inputs and task-specific Jest grading, outside replay. | 是：`docs/USAGE.md` | 否 |
| [`exp1_physical_workload.py`](../scripts/exp1_physical_workload.py) | Frozen Exp1 workload for the existing owned-VM PFN measurement lifecycle. | 是：`docs/records/HOST_PRETTIER14400_INPUTS.md` | 否 |
| [`experiment_disk_guard.py`](../scripts/experiment_disk_guard.py) | Bound project writers and stop their process group before the disk reserve is used. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`experiment_memory.py`](../scripts/experiment_memory.py) | Read an explicitly selected experiment slice; never create or move a cgroup. | 是：`docs/records/EXPERIMENT_MEMORY_SCOPE.md` | 否 |
| [`export_host_copy_example.py`](../scripts/export_host_copy_example.py) | Export numeric metadata excerpts, never task commands, payloads, or live state. | 是：`examples/host-copy-summary/README.md` | 否 |
| [`external_oci.py`](../scripts/external_oci.py) | Fixed external images: verified OCI input and local-only private transport. | 未检出 | 是 |
| [`external_task_metrics.py`](../scripts/external_task_metrics.py) | One live external guest: reuse VMM sampling and metadata-only lower queries. | 是：`docs/records/EXTERNAL_MATPLOTLIB_TEXT_IMPLEMENTATION.md` | 是 |
| [`external_workload.py`](../scripts/external_workload.py) | Pinned external replays; no model, freezing or guest file traversal. | 是：`docs/records/EXTERNAL_C4_IMPLEMENTATION.md` | 是 |
| [`extract_exp1_diagnostic_layer.py`](../scripts/extract_exp1_diagnostic_layer.py) | Extract only a failed run's sealed layer and small template metadata, after hash verification. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`fast_cache_metadata.py`](../scripts/fast_cache_metadata.py) | Array accounting for live sampling; scalar kernel_cache_metadata is the oracle. | 是：`docs/records/PROVIDER_MINCORE_GAP_ONE_LIVE.md` | 否 |
| [`file_cache_metadata.py`](../scripts/file_cache_metadata.py) | Decode non-faulting, named-file cache queries; keep v1 whole-guest data intact. | 是：`results/dynamic-file-cache-offline-20261115T205343/REPORT.md` | 否 |
| [`fixed_frequency_window.py`](../scripts/fixed_frequency_window.py) | Own a bounded frequency lease around an existing Exp1 task window. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`fixed_runner_git_identity.py`](../scripts/fixed_runner_git_identity.py) | Explicit Git identity for runner setup/finalization; frozen actions stay unchanged. | 未检出 | 否 |
| [`git_step_diagnostic.py`](../scripts/git_step_diagnostic.py) | Instrument frozen step 025 without editing its action or stdout/stderr. | 未检出 | 否 |
| [`grpo_action_gate.py`](../scripts/grpo_action_gate.py) | Instrument only a validated working copy of the frozen guest runner. | 是：`docs/records/grpo-per-action-20261121/OFFLINE.md` | 否 |
| [`grpo_cold_points.py`](../scripts/grpo_cold_points.py) | Per-action, cold VMM mapping only; coordinated guest exports, no background scans. | 未检出 | 否 |
| [`guest_cache_capacity.py`](../scripts/guest_cache_capacity.py) | One owned diagnostic guest: periodic clean-file reclaim and bounded demand. | 是：`docs/records/CACHE_CAPACITY_INITIAL_GAP.md` | 否 |
| [`guest_cache_child_fixture.py`](../scripts/guest_cache_child_fixture.py) | One unlocked local file: write/read, then evict only this file's clean cache. | 是：`results/charge-fixture-wait-offline-20261117T061927Z/REPORT.md` | 否 |
| [`guest_cache_exporter.py`](../scripts/guest_cache_exporter.py) | Publish kernel cache metadata on host request in private anonymous memory. | 是：`docs/records/CACHE_OBSERVATION_WINDOW.md` | 否 |
| [`guest_cache_marker.py`](../scripts/guest_cache_marker.py) | Hold an attestation marker while the shared two-boundary cache probe runs. | 未检出 | 否 |
| [`guest_cached_file_inventory.py`](../scripts/guest_cached_file_inventory.py) | Inventory visible ext4 regular files and only touch initially resident pages. | 未检出 | 否 |
| [`guest_command_diagnostic.py`](../scripts/guest_command_diagnostic.py) | Owned command CPU usage and optional process-tree observations; diagnostic only. | 是：`docs/验证报告.md` | 否 |
| [`guest_damon_control.py`](../scripts/guest_damon_control.py) | Bounded DAMON change/check in an explicitly named, newly created guest only. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`guest_diskstats.py`](../scripts/guest_diskstats.py) | Compare guest block-device counters; not pure storage wait or host I/O. | 未检出 | 否 |
| [`guest_exp1_actions.py`](../scripts/guest_exp1_actions.py) | Run the 26 frozen shell actions with one persistent monotonic timer. | 未检出 | 否 |
| [`guest_file_cache_query.py`](../scripts/guest_file_cache_query.py) | Guest-only non-faulting query interface. | 是：`results/dynamic-file-cache-offline-20261115T205343/REPORT.md` | 否 |
| [`guest_file_origins.py`](../scripts/guest_file_origins.py) | Resolve declared regular files through an attested OverlayFS layer order. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`guest_file_type_check.py`](../scripts/guest_file_type_check.py) | Recheck only exported guest PFNs; output raw flags and boundary meminfo. | 未检出 | 否 |
| [`guest_find_diagnostic.py`](../scripts/guest_find_diagnostic.py) | Capture an unchanged shell action and its find/head errors separately. | 未检出 | 否 |
| [`guest_git_wait.py`](../scripts/guest_git_wait.py) | Opt-in native Git events and owned guest process observations; diagnostic only. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`guest_layer_file_state.py`](../scripts/guest_layer_file_state.py) | Check explicit file origins in the pinned one-layer TrEnv-X guest. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`guest_page_cache_control.py`](../scripts/guest_page_cache_control.py) | One-shot file-cache intervention inside an owned diagnostic guest only. | 未检出 | 否 |
| [`guest_pagecache_marker.py`](../scripts/guest_pagecache_marker.py) | Three known pages calibrate whole-cache membership while a private guest runs. | 未检出 | 否 |
| [`guest_performance.py`](../scripts/guest_performance.py) | Guest-wide CPU and per-device block counters; no cache control or host I/O. | 未检出 | 否 |
| [`guest_pfn_fixture.py`](../scripts/guest_pfn_fixture.py) | Known file mappings in one guest process; hold each state for host inspection. | 未检出 | 否 |
| [`guest_runner_lifecycle.py`](../scripts/guest_runner_lifecycle.py) | Diagnostic runner/collector boundaries and dual clock; frozen actions unchanged. | 未检出 | 否 |
| [`guest_runner_phases.py`](../scripts/guest_runner_phases.py) | Five Bash builtin timestamps outside frozen actions; validate against an outer dual clock. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`guest_snapshot_cache_fixture.py`](../scripts/guest_snapshot_cache_fixture.py) | One 16 MiB calibration file, with explicit reads/writes and no file locking. | 未检出 | 否 |
| [`guest_sphinx_env_timing.py`](../scripts/guest_sphinx_env_timing.py) | First-use Sphinx environment command timings; no process scans or cache controls. | 未检出 | 否 |
| [`guest_syscall_bundle.py`](../scripts/guest_syscall_bundle.py) | Bundle the existing host strace and its libraries for a private guest directory. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`guest_task_damon.py`](../scripts/guest_task_damon.py) | Temporarily disable DAMON in one owned 6.1.175 guest, then restore its setting. | 是：`docs/records/PRETTIER_DAMON_PAIR.md` | 否 |
| [`guest_tool_capture.py`](../scripts/guest_tool_capture.py) | Execute a tool call with exact cwd/environment and emit its raw result. | 是：`docs/USAGE.md` | 否 |
| [`host_backing_charge_scope.py`](../scripts/host_backing_charge_scope.py) | Explicit cgroup/sandbox binding for ordinary-file charge queries. | 是：`results/host-page-charge-batch-offline-20261117T053227Z/REPORT.md` | 否 |
| [`host_backing_evidence.py`](../scripts/host_backing_evidence.py) | Opt-in host backing inventory and references; saved-data replay does no live I/O. | 是：`docs/records/CACHE_PAGE_ATTRIBUTION_SCHEME.md` | 否 |
| [`host_backing_pfn_batch.py`](../scripts/host_backing_pfn_batch.py) | Explicit private one-guest full-list PFN calibration; no retries or totals. | 是：`results/host-backing-full-pfn-20261116T082239Z/REPORT.md` | 否 |
| [`host_backing_pfn_live.py`](../scripts/host_backing_pfn_live.py) | Opt-in one-file host PFN receipt while its referenced VMM remains alive. | 是：`results/host-backing-single-pfn-20261116T073428Z/REPORT-final.md` | 否 |
| [`host_backing_pfn_plan.py`](../scripts/host_backing_pfn_plan.py) | Saved-data-only planning and offset coverage for referenced ordinary files. | 是：`docs/records/DYNAMIC_GUEST_FILE_CACHE.md` | 否 |
| [`host_cold_file_read.py`](../scripts/host_cold_file_read.py) | Explicit two-guest calibration: owned-file eviction before creation, sparse residency observations. | 是：`docs/records/HOST_GRPO_COLD_OFFLINE.md` | 否 |
| [`host_creation_controls.py`](../scripts/host_creation_controls.py) | One prepared Django image, four host-only creation controls; no guest commands. | 是：`docs/records/EXTERNAL_DJANGO_HOST_CREATION_CONTROLS.md` | 否 |
| [`host_current_pair.py`](../scripts/host_current_pair.py) | Two cold guests in one group; persistent input adds one post-window file check. | 是：`docs/records/HOST_PERSISTENT_THREE_TASKS_OFFLINE.md` | 否 |
| [`host_deleted_backing.py`](../scripts/host_deleted_backing.py) | Opt-in deleted TMPFS backing query. | 是：`docs/records/HOST_DELETED_BACKING_INTEGRATION.md` | 否 |
| [`host_density.py`](../scripts/host_density.py) | Explicit identical-path density experiment; metadata and two residency queries only. | 未检出 | 否 |
| [`host_existing_cache_owner.py`](../scripts/host_existing_cache_owner.py) | Targeted old regular-file cache ownership during non-faulting mincore lookup. | 是：`docs/records/HOST_PERSISTENT_INPUT_OFFLINE.md` | 否 |
| [`host_expanded_files.py`](../scripts/host_expanded_files.py) | End-of-path residency of owned regular backings; never scan guest files or pause. | 是：`docs/records/PRETTIER_GRPO_EXPANDED_FILES.md` | 是 |
| [`host_file_matched_task.py`](../scripts/host_file_matched_task.py) | Explicit identical-suffix host comparison; existing idle restore mode is unchanged. | 是：`docs/records/HOST_INDEPENDENT_PAIR.md` | 否 |
| [`host_file_page_charge.py`](../scripts/host_file_page_charge.py) | Explicit ordinary-file PFN + memcg observation; no live calls on import. | 是：`results/host-page-charge-20261117T052018Z/REPORT.md` | 否 |
| [`host_file_pfn_query.py`](../scripts/host_file_pfn_query.py) | Opt-in, one pinned regular disk file and one bounded range; no payload reads. | 是：`docs/records/CACHE_PAGE_ATTRIBUTION_SCHEME.md` | 否 |
| [`host_full_rootfs_control.py`](../scripts/host_full_rootfs_control.py) | Complete GRPO/BPO: fixed initial-lower copies, generated layers kept separate. | 是：`docs/records/HOST_FULL_GRPO_IMPLEMENTATION.md` | 否 |
| [`host_grpo_cold_read.py`](../scripts/host_grpo_cold_read.py) | Explicit full GRPO: cold owned initial files, one serial observer, no task barriers. | 未检出 | 否 |
| [`host_independent_task.py`](../scripts/host_independent_task.py) | One verified Prettier checkpoint imported into independent writable services. | 是：`docs/records/HOST_INDEPENDENT_PAIR.md` | 否 |
| [`host_loop_charge.py`](../scripts/host_loop_charge.py) | One-image metadata tracing: actual folio memcg, lifecycle, and rstat completion. | 是：`docs/records/HOST_LOOP_CHARGE_ATTRIBUTION.md` | 否 |
| [`host_mapped_backing.py`](../scripts/host_mapped_backing.py) | Mapped backing identities and additional global cache residency; no data reads. | 是：`docs/records/HOST_MEMORY_COMPACT.md` | 否 |
| [`host_memory_backing_links.py`](../scripts/host_memory_backing_links.py) | Opt-in memory backing reference audit; does not change prior cache observations. | 是：`results/prettier-memory-links-retry-20261115T093749Z/REPORT.md` | 否 |
| [`host_memory_detail_report.py`](../scripts/host_memory_detail_report.py) | Summarize saved host detail without querying processes, devices or payloads. | 是：`docs/records/HOST_SPECIAL_MAPPINGS.md` | 否 |
| [`host_persistent_input.py`](../scripts/host_persistent_input.py) | Explicit disk inputs for current-only tasks and the pair; old RAM seeds are unchanged. | 是：`docs/EXPERIMENT_PLAN.md` | 是 |
| [`host_prefix_compare.py`](../scripts/host_prefix_compare.py) | Metadata-only endpoint observations for identical cold-guest prefixes. | 是：`docs/records/HOST_FULL_SHARED_ALIGNMENT.md` | 否 |
| [`host_pressure.py`](../scripts/host_pressure.py) | Explicit pressure experiments; the allocator stays outside each measurement slice. | 未检出 | 否 |
| [`host_private_files.py`](../scripts/host_private_files.py) | Explicit two-service file-copy control; the old shared-object filter is unchanged. | 是：`docs/records/HOST_QUERY_TOGGLE_OFFLINE.md` | 否 |
| [`host_rollout_shared.py`](../scripts/host_rollout_shared.py) | Selected shared-file observations for complete Prettier GRPO/BPO paths. | 是：`docs/records/HOST_FULL_SHARED_IMPLEMENTATION.md` | 否 |
| [`host_rootfs_layers.py`](../scripts/host_rootfs_layers.py) | Associate live user-rootfs lowers using metadata only; never read layer data. | 是：`docs/records/HOST_PRIVATE_FILE_CONTROL_DESIGN.md` | 是 |
| [`host_scaling.py`](../scripts/host_scaling.py) | One fresh service/cgroup, cumulative 1/2/4/7 guests; no measurement pause. | 是：`docs/records/HOST_FULL_SHARED_ALIGNMENT.md` | 否 |
| [`host_scaling_reference.py`](../scripts/host_scaling_reference.py) | N=1/N=7 reference using the existing selected-object collector, not a new backend. | 是：`docs/records/HOST_SHARING_REFERENCE.md` | 否 |
| [`host_schedule_cache_layers.py`](../scripts/host_schedule_cache_layers.py) | Explicit endpoint cache layers. | 是：`docs/records/paused-native-collector-20261119/REPORT.md` | 否 |
| [`host_schedule_files.py`](../scripts/host_schedule_files.py) | Opt-in endpoint file inventory for all three schedules; metadata and mincore only. | 是：`results/host-backing-evidence-offline-20261115T154810Z/final/REPORT.md` | 否 |
| [`host_special_metadata.py`](../scripts/host_special_metadata.py) | One-shot special mapping metadata; no process memory or backing payload reads. | 是：`docs/records/HOST_SPECIAL_MAPPINGS.md` | 否 |
| [`inspect_cpu_allocation.py`](../scripts/inspect_cpu_allocation.py) | Read-only CPU allocation/policy inventory; never declares idle CPUs exclusive. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`kernel_cache_metadata.py`](../scripts/kernel_cache_metadata.py) | Decode the diagnostic guest's complete file/shmem cache membership and lifetimes. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`kernel_file_cache.py`](../scripts/kernel_file_cache.py) | Read one paused x86 guest's file-cache inode types, bound to its exact ELF. | 未检出 | 否 |
| [`light_memory_round.py`](../scripts/light_memory_round.py) | One sequential, timestamped parent/PSS round. | 是：`docs/records/grpo-per-action-20261121/OFFLINE.md` | 否 |
| [`light_prettier_rollout.py`](../scripts/light_prettier_rollout.py) | Opt-in light rounds alongside the unchanged Prettier business checks. | 是：`docs/records/grpo-per-action-20261121/OFFLINE.md` | 否 |
| [`live_task_cache.py`](../scripts/live_task_cache.py) | Whole-guest cache paired with live host residency during an existing task. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`matplotlib_schedule_inputs.py`](../scripts/matplotlib_schedule_inputs.py) | Pinned Matplotlib same-path seven-instance replay with approved save points. | 是：`docs/records/MATPLOTLIB_SCHEDULE_MATRIX.md` | 否 |
| [`measure_file_physical.py`](../scripts/measure_file_physical.py) | Read-only, scoped file-content PFN collection; raw addresses stay local. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`memory_composition.py`](../scripts/memory_composition.py) | Guest logical composition; never adds guest counters to host physical memory. | 未检出 | 否 |
| [`model_tool_agent.py`](../scripts/model_tool_agent.py) | Host-side model loop; shell actions run only through the captured guest bridge. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`named_guest_file_physical.py`](../scripts/named_guest_file_physical.py) | Join named guest file mappings to attested KVM RAM; raw PFNs remain local. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`official_python_example.py`](../scripts/official_python_example.py) | Run upstream documentation statements, with validation and scoped cleanup. | 未检出 | 否 |
| [`online_task.py`](../scripts/online_task.py) | Task configuration and pinned inputs; model receives no reference patch. | 未检出 | 否 |
| [`owned_thread_wait.py`](../scripts/owned_thread_wait.py) | Bounded bpftrace capture for two caller-verified owned threads. | 是：`docs/records/EXP1_METRICS_AUDIT.md` | 否 |
| [`paused_process_workers.py`](../scripts/paused_process_workers.py) | Each worker owns two existing PID-scoped tracers and its own output directory. | 是：`docs/records/batch-union-cost-20261120/REPORT.md` | 否 |
| [`prettier6604_boundary.py`](../scripts/prettier6604_boundary.py) | Guest state after fixed step 11 or 24; no task commands are executed. | 未检出 | 否 |
| [`prettier6604_inputs.py`](../scripts/prettier6604_inputs.py) | Validate the pinned Exp3 Prettier backbone without contacting a model. | 未检出 | 否 |
| [`prewarm_directories.py`](../scripts/prewarm_directories.py) | Read directory entries only; no regular file content, no symlink traversal. | 未检出 | 否 |
| [`profile_saved_cache_costs.py`](../scripts/profile_saved_cache_costs.py) | Profile saved restored-cache metadata only; no live services or payload reads. | 是：`docs/records/PROVIDER_COST_BREAKDOWN.md` | 否 |
| [`provider_residency_report.py`](../scripts/provider_residency_report.py) | Explain saved provider residency without changing cache admission or metrics. | 是：`docs/records/PROVIDER_COMPACT_PAIR.md` | 否 |
| [`provider_slot_cache.py`](../scripts/provider_slot_cache.py) | Read opt-in slot metadata and pagemap; never read provider payload memory. | 是：`docs/records/PROVIDER_ACCOUNTING_OPTIMIZED.md` | 否 |
| [`query-host-existing-cache.sh`](../scripts/query-host-existing-cache.sh) | 调用 host_existing_cache_owner.py。 | 是：`docs/USAGE.md` | 否 |
| [`ram_page_evidence.py`](../scripts/ram_page_evidence.py) | Persist already-read RAM pagemap triples; no live queries or payload access. | 是：`docs/records/CACHE_PAGE_ATTRIBUTION_SCHEME.md` | 否 |
| [`resume_trenvx_persistent_smoke.py`](../scripts/resume_trenvx_persistent_smoke.py) | Recover completed smoke runs without overwriting the interrupted batch. | 未检出 | 否 |
| [`review_cache_observation_window.py`](../scripts/review_cache_observation_window.py) | Review saved observation intervals, without changing collection or querying. | 是：`docs/records/CACHE_OBSERVATION_WINDOW.md` | 否 |
| [`rollout_cache_sessions.py`](../scripts/rollout_cache_sessions.py) | Explicit page-cache lifecycle adapter; construction is live, tests inject fakes. | 是：`HANDOFF.md` | 否 |
| [`schedule_smoke_metrics.py`](../scripts/schedule_smoke_metrics.py) | Explicit full-profile schedule smoke: seven VMM PSS reads and 19 initial lowers. | 是：`docs/STATUS.md` | 是 |
| [`seven_process_repeats.py`](../scripts/seven_process_repeats.py) | Five fresh sets of workers and guests. | 是：`docs/records/fixed-snapshot-device-20261121/REPORT.md` | 否 |
| [`seven_restored_pages.py`](../scripts/seven_restored_pages.py) | Opt-in synthetic measurement: seven restores, one device, two page tracers. | 是：`docs/records/page-count-divergence-20261121/REPORT.md` | 否 |
| [`shared_task_cache.py`](../scripts/shared_task_cache.py) | Measure one common prefix with all owned VMs paused; join host PFNs once. | 未检出 | 否 |
| [`snapshot_cache_residency.py`](../scripts/snapshot_cache_residency.py) | Query snapshot cache PFNs through mincore, without faulting file contents. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`snapshot_layer_metadata.py`](../scripts/snapshot_layer_metadata.py) | Read only metadata of one raw immutable OverlayBD memory layer. | 是：`docs/records/CACHE_OBSERVATION_WINDOW.md` | 否 |
| [`snapshot_lower_owner.py`](../scripts/snapshot_lower_owner.py) | Explicit sibling-VMM ownership checks; no global process scan. | 是：`HANDOFF.md` | 否 |
| [`sphinx7590_boundary.py`](../scripts/sphinx7590_boundary.py) | Sphinx step-29 file/progress boundary; strict original exits, no SIGPIPE exception. | 未检出 | 否 |
| [`sphinx7590_check.py`](../scripts/sphinx7590_check.py) | Guest-only Sphinx reproducer and selected tests; never install dependencies. | 未检出 | 否 |
| [`sphinx7590_inputs.py`](../scripts/sphinx7590_inputs.py) | Pinned Sphinx inputs and strict grading of its 25 selected C++ tests. | 是：`docs/records/HOST_CURRENT_SPHINX_SAMPLING_PAIR.md` | 否 |
| [`sphinx_env_timing.py`](../scripts/sphinx_env_timing.py) | Fixed eleven-action prefix and output checks for the separate environment timing diagnostic. | 未检出 | 否 |
| [`task_metrics_prefix.py`](../scripts/task_metrics_prefix.py) | Short frozen Sphinx prefix and matching sampling variants; no model or task repair. | 是：`docs/records/COLD_START_METRICS_OFFLINE.md` | 否 |
| [`task_physical_cache.py`](../scripts/task_physical_cache.py) | Reuse the calibrated paused file-LRU probe at explicit task boundaries. | 是：`docs/records/LIVE_CACHE_CHILD_SCOPE.md` | 否 |
| [`test_trenvx_serial_marker.py`](../scripts/test_trenvx_serial_marker.py) | Regression for fragmented serial readiness output; no VM or service access. | 是：`docs/records/FILE_PHYSICAL_MEMORY.md` | 否 |
| [`text_editing_schedule_inputs.py`](../scripts/text_editing_schedule_inputs.py) | Pinned text editing: seven identical original paths with 33/46-step checkpoints. | 是：`docs/records/TEXT_EDITING_SCHEDULE_MATRIX.md` | 否 |
| [`tool_trajectory.py`](../scripts/tool_trajectory.py) | Capture actual tool calls, freeze their results, and replay through the same bridge. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`trenvx_dax_init.sh`](../scripts/trenvx_dax_init.sh) | 未写用途说明；见源码。 | 未检出 | 否 |
| [`trenvx_dax_restore_init.sh`](../scripts/trenvx_dax_restore_init.sh) | 未写用途说明；见源码。 | 未检出 | 否 |
| [`trenvx_diagnostic_metrics.py`](../scripts/trenvx_diagnostic_metrics.py) | Opt-in controller timings and boundary-only VMM memory observations. | 未检出 | 否 |
| [`trenvx_file_diagnostic.py`](../scripts/trenvx_file_diagnostic.py) | Diagnostic boundary measurement; anonymous verification can warm host cache. | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`trenvx_kernel_cache.py`](../scripts/trenvx_kernel_cache.py) | Exact TrEnv-X kernel layout and resident-only private RAM snapshot reads. | 未检出 | 否 |
| [`trenvx_kvm_capture.py`](../scripts/trenvx_kvm_capture.py) | Capture KVM registrations in the caller's private PID namespace and its child. | 未检出 | 否 |
| [`trenvx_named_guest_files.py`](../scripts/trenvx_named_guest_files.py) | SDK bridge for an initially resident writable-file subset; raw data stays local. | 未检出 | 否 |
| [`trenvx_whole_cache.py`](../scripts/trenvx_whole_cache.py) | Whole guest file-LRU and owned backing-cache observations, with PFN unions. | 未检出 | 否 |
| [`verify-initial-acceptance.sh`](../scripts/verify-initial-acceptance.sh) | 调用 verify_initial_acceptance.py。 | 是：`docs/EXPERIMENT_PLAN.md` | 否 |
| [`verify_initial_acceptance.py`](../scripts/verify_initial_acceptance.py) | Recompute fixed initial acceptance in a new directory, with writes forbidden during audit. | 是：`docs/records/ACCEPTANCE_TARGET_REVIEW_20261012.md` | 否 |
| [`verify_provider_slot_lifetime.py`](../scripts/verify_provider_slot_lifetime.py) | Three restore cohorts. | 是：`docs/records/branch-consolidation-20261122/REPORT.md` | 否 |
| [`vm_pfn_fixture.py`](../scripts/vm_pfn_fixture.py) | Host checks for known mappings, called within the existing VM smoke lifecycle. | 未检出 | 否 |
| [`vmm_page_evidence.py`](../scripts/vmm_page_evidence.py) | Opt-in full VMM mapping metadata and non-RAM pagemap triples; no payload reads. | 是：`results/io-uring-page-evidence-offline-20261116T051647Z/REPORT.md` | 否 |
| [`working_set_points.py`](../scripts/working_set_points.py) | Opt-in guest counter reads, embedded in the already scheduled content command. | 未检出 | 否 |
| [`xarray6992_boundary.py`](../scripts/xarray6992_boundary.py) | Capture the frozen Xarray step-22 boundary without executing task actions. | 未检出 | 否 |
| [`xarray6992_check.py`](../scripts/xarray6992_check.py) | Guest oracle or isolated post-replay benchmark testing; never install packages. | 未检出 | 否 |
| [`xarray6992_inputs.py`](../scripts/xarray6992_inputs.py) | Pinned Xarray backbone inputs and strict parsing of its selected pytest cases. | 未检出 | 否 |
| [`xarray6992_offline_image.py`](../scripts/xarray6992_offline_image.py) | Local OCI transport for one owned service; conversion stays native. | 是：`docs/records/HOST_CURRENT_XARRAY_SAMPLING_ATTEMPT.md` | 否 |
| [`xarray6992_test_ids.py`](../scripts/xarray6992_test_ids.py) | Resolve whitespace-truncated benchmark IDs using uniquely collected pytest IDs. | 未检出 | 否 |
