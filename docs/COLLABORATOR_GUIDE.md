# 从离线自检到真实任务

**验证代码**只需运行 [README](../README.md) 中的离线命令。若要运行发布树保留的所有测试：

```bash
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

这些用例使用合成输入、临时进程和模拟的后端调用。它们不验证本机具备 KVM、镜像或执行真实任务的权限。

**验证输入**需要已经准备好的实验主机。先从下表选择配置，核对其中的本地输入和参考目录，再执行检查。例如：

```bash
bash scripts/use-platform.sh check configs/platform-prettier6604.json --offline
```

| 任务 | 单路径 | 调度入口 |
|---|---|---|
| Prettier #6604，29 动作 | [基础配置](../configs/platform-prettier6604.json) | [GRPO](../configs/platform-prettier6604-grpo.json)、[BPO](../configs/platform-prettier6604-bpo.json)、[TVcache](../configs/platform-prettier6604-tvcache.json) |
| Xarray #6992，35 动作 | [基础配置](../configs/platform-xarray6992.json) | [端点配置](../configs/platform-xarray6992-endpoint-metrics.json) |
| Sphinx #7590，35 动作 | [基础配置](../configs/platform-sphinx7590.json) | [端点配置](../configs/platform-sphinx7590-endpoint-metrics.json) |

两个 Python 任务由 [调度准备脚本](../scripts/prepare_python_schedule_matrix.py) 根据端点配置和已冻结输入读取七角色的段边界。配置文件不是镜像或轨迹本身。

**运行真实任务**还需要固定版本的上游源码、本地镜像、`runtime/bin/aenv`、独立源服务，以及 KVM、Docker、systemd、cgroup v2、挂载和 loop 权限。配置里的路径属于原实验主机；在自己的副本中指定输入，先过空间和资源归属检查，不要降低预算或清理别人的卷。一次运行是否通过，看动作和预期退出码、补丁、官方测试及资源清理，而不是只看沙箱是否创建成功。

测量结果按[宿主物理内存口径](HOST_PHYSICAL_METRICS.md)解释。复核旧实验请从归档读取原日志，不把不同运行的读数拼成同一次测量。

发布树保留核心入口递归调用的模块和固定路径夹具，不是历次实验的整套工作目录。例如平台会导入 `verify_initial_acceptance.py` 的只读审计工具；独立重演 10 月的旧验收需在归档分支使用当时的清单、预期报告和原机输入。
