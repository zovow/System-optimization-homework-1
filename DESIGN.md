# LLVM BOLT 冷代码段的函数入口对齐

## 为什么改冷代码段

在 x86-64 上，BOLT 默认尝试把函数入口放到 64 字节边界上，一次可选对齐最多填充 32 字节。默认的紧凑对齐策略还会按热片段或冷片段的大小收紧上限，但两者用的是同一个全局参数。我想知道，保留热段的对齐方式，只去掉冷段的可选入口填充，能省出多少字节。[对齐参数](https://github.com/llvm/llvm-project/blob/4a3723bda1a66665b8a6a2a9e3d2af3abddee256/bolt/lib/Utils/CommandLineOpts.cpp) · [主线对齐器](https://github.com/llvm/llvm-project/blob/4a3723bda1a66665b8a6a2a9e3d2af3abddee256/bolt/lib/Passes/Aligner.cpp)

实验用的是 11 月 30 日的 LLVM 主线 `4a3723b`。这个版本的 `--align-functions-max-bytes` 同时限制热段和冷段的入口填充，`--x86-align-branch-boundary-hot-only` 管的是分支指令对齐。主线在估算代码布局时会分别记录各段的最大对齐值，发射代码时没有单独控制冷段入口填充的选项。[版本锁定](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#upstreamlockjson) · [主线发射代码](https://github.com/llvm/llvm-project/blob/4a3723bda1a66665b8a6a2a9e3d2af3abddee256/bolt/lib/Core/BinaryEmitter.cpp)

## 补丁怎么改

`.text.cold` 里既有热函数拆出的冷片段，也有整体被分到冷段的函数。只看函数的片段编号会漏掉后者，所以补丁把判断放在 `BinaryEmitter::emitFunction` 里。BOLT 到这里已经知道本次要写入哪个输出段。[代码段分配](https://github.com/llvm/llvm-project/blob/4a3723bda1a66665b8a6a2a9e3d2af3abddee256/bolt/lib/Passes/BinaryPasses.cpp)

新增开关 `--compact-cold-function-alignment`，默认关闭。开启后，只有目标是 x86-64 ELF、启用了重定位、至少有一个函数带 profile，且本次输出到 `.text.cold` 时，才省去可选入口对齐。段起始对齐、`Function.getMinAlign()` 指定的最低入口对齐，以及用户显式要求的填充，都照常处理。后续符号定义、指令发射和重定位仍由 BOLT 和 LLVM MC 完成。每个入口只做一次条件判断，无须再遍历函数或扩展 profile 格式。[代码补丁与回归用例](https://github.com/zovow/System-optimization-homework-1/blob/main/0001-compact-cold-function-alignment.patch)

能省多少取决于冷段里原有的可选填充。没有冷段、没有 profile、关闭重定位，或者可选填充上限本来就是 0 时，这个开关应产生相同的输出。补丁只处理主冷段 `.text.cold`。

## 实验怎么跑

原版和修改版用同一份 LLVM 源码和同一套编译选项。先构建原版，再应用补丁增量编译。计时在原生 x86-64 Linux 服务器上进行，处理器是 Intel Xeon Gold 6326，实验绑定逻辑 CPU 2。另在 Apple Silicon 的 Linux 虚拟机上加载 Docker 镜像，用 amd64 转译完成镜像内的功能检查。提交镜像仅保留实验所需的运行环境，重新加载后，测试输入、程序输出、段布局和未触发优化时的检查记录均与原生实验一致。[构建记录](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#buildjson) · [原生实验环境](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#environmentjson) · [镜像验证日志](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#dockerlog)

| 应用 | 用于收集 profile 的输入 | 用于验证的输入 |
|---|---|---|
| SQLite CLI 3.54.1 | 在 30,000 行上跑聚合和连接查询 | 聚合用 160,000 行，连接用 190,000 行，另测 UNIQUE 约束冲突 |
| bzip2 1.0.8 | 用 SQLite 头文件和 bzip2 文档跑压缩、解压，合并两份 profile | 用 SQLite 的 C 源文件跑压缩、解压，另测截断的压缩流 |

两个程序都用 GCC 9.4 和 `-O2 -g -fno-reorder-blocks-and-partition -Wl,--emit-relocs` 编译。同一程序的各组实验使用相同的软件插桩 profile、ExtTSP 基本块排序、CDSort 函数排序、冷热拆分和 CFG 检查。重写时加上 `--bolt-info=0`，避免记录的命令行影响整文件比较。[应用构建记录](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#applicationsjson) · [输入哈希](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#inputsjson) · [重写命令](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#commandsjsonl)

比较五种配置。主线分别用默认设置、全局填充上限 16 字节和 0 字节，修改版分别关闭和打开冷段优化。五种配置都做功能检查。计时时，去掉与原版逐字节相同的关闭组。剩下四种配置各预热一次，再按负载跑 21 组。每组依次运行四种配置，组内顺序用种子 20261130 随机打乱。336 条耗时包含进程创建和输出写入，用单调时钟配合阻塞等待测量，输出哈希在计时结束后核对。

## 代码段大小

| 应用与段 | 主线默认 / B | 全局 16 / B | 全局 0 / B | 仅冷段 / B | 相对默认减少 |
|---|---:|---:|---:|---:|---:|
| SQLite `.text` | 267,860 | 263,956 | 262,536 | 267,860 | 0.00% |
| SQLite `.text.cold` | 714,620 | 703,528 | 699,486 | 699,486 | 2.12% |
| bzip2 `.text` | 38,392 | 38,078 | 38,026 | 38,392 | 0.00% |
| bzip2 `.text.cold` | 24,555 | 24,171 | 24,049 | 24,049 | 2.06% |

两个程序使用冷段优化后，`.text.cold` 的大小都和全局上限设为 0 时一样。SQLite 少了 15,134 B，bzip2 少了 506 B。冷段中落在 64 字节边界上的入口数，SQLite 从 997 个降到 55 个，bzip2 从 37 个降到 1 个。

与主线默认相比，两个程序热段的函数符号和入口相对地址都一致。跨段引用的地址会随冷段布局调整，因此热段的字节哈希有变化。完整 ELF 的大小分别仍为 4,705,488 B 和 4,221,312 B。表中量的是代码段的长度，其中还包括跳转编码等因素引起的变化。[ELF 布局明细](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#layoutjson)

## 运行时间

四列耗时各取 21 次运行的中位数。配对速度比是同一组内的主线默认耗时除以仅冷段优化耗时，再对 21 个比值取中位数。比值大于 1 表示仅冷段优化更快。95% 区间用 10,000 次配对重采样计算，取百分位数。

| 负载 | 主线默认 / ms | 全局 16 / ms | 全局 0 / ms | 仅冷段 / ms | 配对速度比 | 95% 区间 |
|---|---:|---:|---:|---:|---:|---:|
| SQLite 聚合 | 1,445.172 | 1,440.127 | 1,438.399 | 1,443.620 | 1.00108 | [0.99932, 1.00229] |
| SQLite 连接 | 777.077 | 776.789 | 773.270 | 775.962 | 1.00048 | [0.99704, 1.00261] |
| bzip2 压缩 | 671.916 | 672.983 | 672.599 | 672.083 | 0.99992 | [0.99795, 1.00117] |
| bzip2 解压 | 282.783 | 279.478 | 278.558 | 282.838 | 0.99820 | [0.99298, 1.00292] |

四项速度比的 95% 区间都包含 1。这轮计时没有测出明确的加速或减速。[逐次计时](https://github.com/zovow/System-optimization-homework-1/blob/main/results/timings.csv) · [统计汇总](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#summaryjson)

## 功能检查

两种程序共通过 30 项输出对照。每项比较原始程序和重写版本的退出码、标准输出和标准错误。SQLite 额外检查 `PRAGMA integrity_check`，bzip2 则用独立解码器核对压缩结果，并比对解压内容。两个程序在开关关闭、没有 profile、关闭重定位和全局上限为 0 的对照里，输出 ELF 的 SHA-256 均匹配对应基准。[输出对照](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#correctnessjson) · [整文件检查](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#guardsjson)

汇编回归用例构造了两个冷片段和两个完整的冷函数，四者都长 6 字节。用例将对齐边界设为 64 字节，可选填充上限设为 63 字节。关掉优化时，相邻入口相隔 64 字节。打开后，相隔 6 字节。用例还覆盖两种不触发优化的情况，一种有冷段但没有 profile，另一种用合成 profile 让所有函数和分支都活跃，因而没有冷段。这两种情况下，开关前后的 ELF 逐字节相同。该定向用例已通过 lit 测试，完整的 BOLT 测试套件未运行。[回归日志（本机路径已简写）](https://github.com/zovow/System-optimization-homework-1/blob/main/results/README.md#litlog)

## 实验范围

目前在 SQLite 和 bzip2 上都观察到了冷段缩小。实验未测驻留内存、缺页、硬件性能计数器或冷启动延迟。共享服务器的负载和频率会影响计时。如果训练时很少执行的代码在实际使用中变成了热点，入口对齐仍可能影响取指和运行时间。其他架构、带编号的冷子段以及全部异常展开路径也有待验证。

## 分工

我提出按输出段识别冷代码，只省去主冷段的可选入口对齐。Codex 根据这一思路编写补丁、定向用例和实验脚本，并协助构建、运行实验、核对结果和整理文档。
