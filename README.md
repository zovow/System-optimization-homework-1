# 项目一 · LLVM BOLT 冷代码段对齐

基于 11 月 30 日的 LLVM 主线 `4a3723b`，新增 `--compact-cold-function-alignment`，只省去主冷代码段中可选的函数入口对齐。SQLite 与 bzip2 的 `.text.cold` 分别缩小 2.12% 和 2.06%。

代码补丁、设计文档及复现说明见本仓库。Docker 镜像单独放在 [Releases](https://github.com/zovow/System-optimization-homework-1/releases)，提交记录见 [Issues](https://github.com/zovow/System-optimization-homework-1/issues)。
