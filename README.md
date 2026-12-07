# AgentSandboxBench

在真实沙箱里重放同一组工具动作，回答两个问题：**每个沙箱在宿主机上实际占了多少内存？少留文件缓存，换来多少读盘和等待？** 项目以 AgentENV 为主要后端，保留原平台入口需要的 TrEnv-X 适配。固定任务包括 Prettier #6604、Xarray #6992 和 Sphinx #7590。

## 先跑离线检查

在已安装 Bash、Python 3.12 及 [Python 依赖](requirements-release.txt) 的 Linux 主机上执行：

```bash
bash scripts/check-platform-offline.sh
```

看到 `status=PASS scope=platform-offline` 表示平台离线用例通过。此命令不拉镜像、不启动沙箱。实跑另需本地固定镜像、冻结输入、参考结果和已准备的后端服务，见[协作者指南](docs/COLLABORATOR_GUIDE.md)。

```text
scripts/       任务入口、调度、宿主与 guest 采集器
configs/       固定任务与调度配置
tests/         离线平台测试
backend/       后端适配
patches/       上游补丁
third_party/   上游许可证
docs/          指标定义、结果摘要及少数运行时依赖
```

## 核心结果速览

| 问题 | 实测结果 | 阅读 |
|---|---|---|
| 能否在一秒内核对七支的缓存物理页？ | 同一快照连续五批，派发到去重结果可用中位 924.777 ms；最慢批余 40.747 ms，不含挂载探针。 | [测量结果](docs/MEASUREMENT_SUMMARY.md) |
| 工具运行时能否区分宿主驻留与 guest 缓存？ | Prettier GRPO 有 189/189 个动作后核对点。同次分解中，约 99.8% 的动作点宿主 PSS 峰值来自 Guest RAM；guest 自己的已用峰值中约六成是缓存与缓冲区。 | [指标口径](docs/HOST_PHYSICAL_METRICS.md) |
| 推理空窗是否值得还页？ | 七沙箱 TVcache、每窗 4 秒：两任务各三轮，规整相对等时等待均降低 PSS 峰值、加权均值与积分。原生 DAMON 水位不是文件缓存上限。 | [缓存控制结果](docs/PAGE_CACHE_CONTROL_SUMMARY.md) |

完整的**已提交**历史在 `archive/research-log-202612`（`dc93a79`），可用 `git ls-tree archive/research-log-202612 docs/records/` 查看。后续研究分支和原实验主机上的未跟踪记录不在该归档快照中；结果摘要注明了各自来源。
