# BOLT 冷代码段入口对齐

[看 C++ 实现](lib/Core/BinaryEmitter.cpp#L310-L334) · [看回归测试](test/X86/compact-cold-function-alignment.s) · [看实验脚本](../scripts/experiment.py) · [用提交镜像复现](../README.md#复现实验)

## 改动在哪里

在 [BinaryEmitter.cpp 第 57 行](lib/Core/BinaryEmitter.cpp#L57-L61) 注册开关 `--compact-cold-function-alignment`，默认关闭。

[第 310–334 行](lib/Core/BinaryEmitter.cpp#L310-L334) 是实际生效的位置。函数的最低对齐先执行。开启优化后，对带重定位、已有 profile 的 x86-64 ELF，发射到主冷段的代码跳过下一次可选对齐。这里用输出段判断，所以能同时处理热函数拆出的冷片段和整体放进冷段的函数。

[汇编用例](test/X86/compact-cold-function-alignment.s#L1-L35) 构造了四个长度为 6 字节的入口。关闭优化时，相邻入口相隔 64 字节，开启后相隔 6 字节。用例还检查了没有 profile 和没有冷代码两种情况。

## 实验怎么验证

[实验脚本](../scripts/experiment.py) 与提交镜像里的 `/project/scripts/experiment.py` 一致。

| 步骤 | 对应代码 |
| --- | --- |
| 构造 SQLite 和 bzip2 训练、测试输入 | [生成输入](../scripts/experiment.py#L166-L179) |
| 收集 profile，按五种配置重写程序 | [插桩与重写](../scripts/experiment.py#L236-L269) |
| 检查段大小、入口位置、未触发优化的场景和程序输出 | [对照检查](../scripts/experiment.py#L270-L309) |
| 按组随机安排执行顺序，计算配对速度比及区间 | [计时与统计](../scripts/experiment.py#L310-L344) |

[设计文档](../DESIGN.md)给出了实验结果和适用范围。[实验记录](../results/README.md)保留了构建参数、运行命令和校验值。

## 对照原始补丁

本目录沿用 [LLVM 4a3723b](https://github.com/llvm/llvm-project/tree/4a3723bda1a66665b8a6a2a9e3d2af3abddee256/bolt) 的目录结构，包含应用[项目补丁](../0001-compact-cold-function-alignment.patch)后的两个完整文件。BOLT 源码保留[上游许可](LICENSE.TXT)。未改动的 LLVM 文件按[版本记录](../upstream.lock.json)获取。

在仓库根目录运行下面的命令。[构建脚本](../scripts/build.sh)下载并校验 LLVM 源码包，将补丁应用到临时目录，再逐字节比较这两个文件。加上 `--check` 时无需编译 LLVM。

```bash
bash scripts/build.sh --check
```

## 从源码构建

在 x86-64 Linux 上准备 GCC、G++、CMake 3.31 或更高版本、Ninja、Git、Python 3、curl、tar、xz 和 Docker。以下命令在仓库根目录执行。

```bash
python3 scripts/prepare_workloads.py
JOBS=4 bash scripts/build.sh
bash scripts/package.sh
run_dir=$(mktemp -d "$PWD/check.XXXXXXXX")
docker run --rm --platform=linux/amd64 -v "$run_dir:/results" bolt-cold-align:20261130-local
```

[负载准备脚本](../scripts/prepare_workloads.py)按[版本及校验值](../workloads/sources/sources.lock.json)下载 SQLite 和 bzip2，经[校验解压](../scripts/unpack_sources.py)后[编译并检查 bzip2 样例](../scripts/build_apps.py)。构建 BOLT 时先编译原版，再应用补丁增量编译。

[打包脚本](../scripts/package.sh)先构建[包含工具的镜像](../docker/Dockerfile)，再[复制实验所需的程序和运行库](../docker/runtime/stage-runtime.sh)，生成[运行镜像](../docker/runtime/Dockerfile)。[归档脚本](../docker/repack.py)校验文件层，最终导出 `artifacts/bolt-cold-align_20261130-local.docker.tar.xz`。

本地编译器和系统库版本可能影响二进制文件及段大小。复核原始实验数据时请用[已发布的镜像](https://github.com/zovow/System-optimization-homework-1/releases/tag/project1-20261130)，标签为 `bolt-cold-align:20261130-submit`。
