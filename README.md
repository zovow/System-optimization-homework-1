# 项目一 · LLVM BOLT 冷代码段对齐

BOLT 会为函数入口对齐插入填充字节。我想试试只省去冷代码段里可选的入口填充，看看能省多少空间。新增选项 `--compact-cold-function-alignment`，默认关闭。

用 SQLite 和 bzip2 实测，`.text.cold` 分别缩小了 **2.12%** 和 **2.06%**。两者的热段大小、热段函数入口相对位置和整个 ELF 的大小都相同。四组负载的计时没有显示明确的加速或减速。[实验结果](DESIGN.md#代码段大小)

原版和修改版都用 11 月 30 日的 LLVM 主线提交 `4a3723b` 构建。[完整提交号和源码地址](results/README.md#upstreamlockjson)

- [代码补丁和回归用例](0001-compact-cold-function-alignment.patch)
- [Docker 镜像（Linux/amd64）](https://github.com/zovow/System-optimization-homework-1/releases/download/project1-20261130/bolt-cold-align_20261130.docker.tar.xz)
- [设计文档](DESIGN.md)
- [原生实验记录](results/)和[构建记录](results/README.md#buildjson)

## 复现实验

下载上面的 Docker 镜像，在下载目录运行以下命令。镜像里有原版和修改版 BOLT、插桩运行库、SQLite、bzip2 和实验脚本。默认会重新收集运行剖面（profile）、重写两个程序，并检查 ELF 布局和程序输出。每次实验用一个空目录存结果。

```bash
docker load -i bolt-cold-align_20261130.docker.tar.xz
run_dir=$(mktemp -d "$PWD/check.XXXXXXXX")
docker run --rm --platform=linux/amd64 -v "$run_dir:/results" bolt-cold-align:20261130-submit
```

看到 `All correctness checks passed` 表示功能检查通过。`$run_dir` 下的 `layout.json` 记录各段大小，`guards.json` 记录开关未生效时的整文件比较，`correctness.json` 记录 30 项输出对照。

性能数据请在原生 x86-64 Linux 上测。下面的命令会选择一个可用的逻辑 CPU 并固定亲和性，每个负载跑 21 组。Apple Silicon 等支持 amd64 转译的环境可用上一条命令做功能检查。

```bash
run_dir=$(mktemp -d "$PWD/native.XXXXXXXX")
docker run --rm --platform=linux/amd64 -v "$run_dir:/results" bolt-cold-align:20261130-submit \
  python3 scripts/experiment.py --baseline /opt/bolt-baseline/bin/llvm-bolt \
  --bolt /opt/bolt/bin/llvm-bolt --merge-fdata /opt/bolt/bin/merge-fdata \
  --apps workloads/prebuilt --sources workloads/sources --out /results --trials 21
```

## 补丁与校验

将[补丁](https://github.com/zovow/System-optimization-homework-1/releases/download/project1-20261130/0001-compact-cold-function-alignment.patch)下载到本地，在上述 LLVM 提交的干净源码目录里运行下面两条命令。把 `/path/to` 换成补丁所在的目录。

```bash
git apply --check /path/to/0001-compact-cold-function-alignment.patch
git apply /path/to/0001-compact-cold-function-alignment.patch
```

补丁里还包含 `bolt/test/X86/compact-cold-function-alignment.s`。在启用 BOLT 测试的构建目录中，可以用 `bin/llvm-lit -v /path/to/llvm-project/bolt/test/X86/compact-cold-function-alignment.s` 运行。

[提交镜像](https://github.com/zovow/System-optimization-homework-1/releases/download/project1-20261130/bolt-cold-align_20261130.docker.tar.xz)的 SHA-256 为 `e74a060fd64632bb2a0392cd858c6762b8e4d3340b6a5fb04309614b1b429559`。镜像内的 BOLT 可执行文件和测试负载与原生实验一致。完整计时数据见[逐次记录](results/timings.csv)和[统计汇总](results/README.md#summaryjson)。
