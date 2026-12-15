# 实验记录

[设计文档](../DESIGN.md) · [336 条原生计时记录](timings.csv) · [复现命令](../README.md#复现实验)

原生计时组内随机排列四种配置，每项负载运行 21 组。`timings.csv` 的 `ns` 列以纳秒为单位。以下各节可以展开查看对应记录。

## upstream.lock.json

<details>
<summary>LLVM 基线</summary>

```json
{
  "repository": "https://github.com/llvm/llvm-project",
  "ref": "refs/heads/main",
  "observed_at": "2026-11-30T19:34:00+08:00",
  "commit": "4a3723bda1a66665b8a6a2a9e3d2af3abddee256",
  "commit_utc": "2026-11-30T11:17:23Z",
  "tree": "a7384cddcf919153f818cf0b544c979d6e9d350e",
  "archive": "https://codeload.github.com/llvm/llvm-project/tar.gz/4a3723bda1a66665b8a6a2a9e3d2af3abddee256",
  "archive_sha256": "86a762aec31fad724bbbf42dff3b0ea3f0e5338998ca7cec86b042aa40408f6f"
}
```

</details>

## build.json

下载后请用 `docker.sha256` 校验镜像文件。`docker.image` 是本次加载后 `docker image inspect` 返回的 ID，`archive_config_digest` 是归档内配置文件的摘要。

<details>
<summary>构建记录与镜像校验（docker 对应本次提交，original_docker 对应最初验证使用的镜像）
</summary>

```json
{
  "upstream": {
    "repository": "https://github.com/llvm/llvm-project",
    "ref": "refs/heads/main",
    "observed_at": "2026-11-30T19:34:00+08:00",
    "commit": "4a3723bda1a66665b8a6a2a9e3d2af3abddee256",
    "commit_utc": "2026-11-30T11:17:23Z",
    "tree": "a7384cddcf919153f818cf0b544c979d6e9d350e",
    "archive": "https://codeload.github.com/llvm/llvm-project/tar.gz/4a3723bda1a66665b8a6a2a9e3d2af3abddee256",
    "archive_sha256": "86a762aec31fad724bbbf42dff3b0ea3f0e5338998ca7cec86b042aa40408f6f"
  },
  "source_archive_bytes": 330112229,
  "verified_tar_commit_comment": "4a3723bda1a66665b8a6a2a9e3d2af3abddee256",
  "upstream_binary_emitter_git_blob": "3094387fa07815f3907b9deb8a6978129bd896fb",
  "patch_sha256": "9dfea5ded14f3fc4229efb13bf0e36975911b83e605ecfcb86f15c9f6d38f483",
  "patch_apply_check": "Passed on unmodified source; applied files compared against compiled emitter and tested fixture.",
  "compiler": "Apple clang version 21.0.0 (clang-2100.1.1.101)",
  "cmake": "cmake version 4.4.3",
  "generator": "Ninja",
  "target": "x86_64-linux-gnu, Ubuntu 20.04 sysroot; glibc 2.31, static GCC 9 C++ runtime",
  "configuration": {
    "type": "Release -O1 -DNDEBUG",
    "LLVM_ENABLE_ASSERTIONS": "ON",
    "LLVM_TARGETS_TO_BUILD": "X86",
    "LLVM_ENABLE_PROJECTS": "bolt",
    "LLVM_ENABLE_ZLIB": "OFF",
    "LLVM_ENABLE_ZSTD": "OFF",
    "LLVM_ENABLE_LIBXML2": "OFF",
    "LLVM_ENABLE_CURL": "OFF",
    "LLVM_ENABLE_HTTPLIB": "OFF",
    "host_tools": "llvm-tblgen and llvm-min-tblgen from pinned source",
    "BOLT_ENABLE_RUNTIME": "OFF for cross build; separately built from same bolt/runtime with BOLT_BUILT_STANDALONE=ON",
    "stripping": "llvm-strip --strip-unneeded"
  },
  "artifacts": {
    "baseline/LICENSE.TXT": {
      "bytes": 15141,
      "sha256": "8d85c1057d742e597985c7d4e6320b015a9139385cff4cbae06ffc0ebe89afee"
    },
    "baseline/bin/llvm-bolt": {
      "bytes": 48199552,
      "sha256": "2015a765f0f69acba153cb36e77859b1bd62f51e9b72961919438afc2d414c18"
    },
    "baseline/bin/merge-fdata": {
      "bytes": 1447328,
      "sha256": "5642bb2a48fd3347d4e236a6d68d46347091e968a4feb0a090717158a84cdd4f"
    },
    "baseline/lib/libbolt_rt_hugify.a": {
      "bytes": 4684,
      "sha256": "73fc2e7d61507c9e58a9b4b64d91e278708a24c8ebc05a8d769dcb2afd0c4f3a"
    },
    "baseline/lib/libbolt_rt_instr.a": {
      "bytes": 41508,
      "sha256": "70792fa8eae68116c33ae53cd00e9f4b65f64c264e74799cfeb1769d61d13349"
    },
    "patched/LICENSE.TXT": {
      "bytes": 15141,
      "sha256": "8d85c1057d742e597985c7d4e6320b015a9139385cff4cbae06ffc0ebe89afee"
    },
    "patched/bin/llvm-bolt": {
      "bytes": 48199936,
      "sha256": "427c33ddbd4d8d624992ee45737508147eeb280d99dd10cfe118d55f2b07e6fe"
    },
    "patched/bin/merge-fdata": {
      "bytes": 1447328,
      "sha256": "5642bb2a48fd3347d4e236a6d68d46347091e968a4feb0a090717158a84cdd4f"
    },
    "patched/lib/libbolt_rt_hugify.a": {
      "bytes": 4684,
      "sha256": "73fc2e7d61507c9e58a9b4b64d91e278708a24c8ebc05a8d769dcb2afd0c4f3a"
    },
    "patched/lib/libbolt_rt_instr.a": {
      "bytes": 41508,
      "sha256": "70792fa8eae68116c33ae53cd00e9f4b65f64c264e74799cfeb1769d61d13349"
    }
  },
  "regression": "LLVM lit on the single added fixture. macOS orchestration with ELF assembler/linker and FileCheck, llvm-bolt runs in Linux using Rosetta; no full BOLT suite.",
  "original_docker": {
    "platform": "linux/amd64",
    "image": "sha256:bff0904ebdf07d78c87d00a29083a867be07638bfaceb4cee9f4397c5f32bbeb",
    "sha256": "8e509def57e13e90f703da92806808e1c55e292f960fd8a4126893730f218510"
  },
  "docker": {
    "platform": "linux/amd64",
    "image": "sha256:a8209c193460173753e25bbfa867760359ae4daeef1e4d4dc731aad37d95dd3d",
    "tag": "bolt-cold-align:20261130-submit",
    "file": "bolt-cold-align_20261130.docker.tar.xz",
    "sha256": "e74a060fd64632bb2a0392cd858c6762b8e4d3340b6a5fb04309614b1b429559",
    "verified_by": "docker load and default run. inputs, correctness, guards and layout identical to original native records.",
    "archive_config_digest": "sha256:16d4ae9665b3a4efce37172be0943400abefa344c27a1f5ad0766bc845078ab5",
    "layer_diff_id": "sha256:cae1b1bb90bcd7501776f158a0d6af4d18b160d13fb3a567311c5d9c5600f95b"
  }
}
```

</details>

## applications.json

<details>
<summary>测试程序</summary>

```json
{
  "compiler": "gcc (Ubuntu 9.4.0-1ubuntu1~20.04.3) 9.4.0",
  "flags": [
    "-O2",
    "-g",
    "-fno-reorder-blocks-and-partition",
    "-Wl,--emit-relocs"
  ],
  "source_lock": {
    "download_date": "2026-11-19",
    "sources": [
      {
        "filename": "sqlite-amalgamation-3540100.zip",
        "url": "https://sqlite.org/2026/sqlite-amalgamation-3540100.zip",
        "bytes": 2990966,
        "sha256": "0a9c8e34352dad46006aa82836d5383bff9dc6bc9ce5a60553c05aa30e6ad1f9",
        "sha3_256": "92281c86e2957f9b9305890f9ac04204caa7b677cc868dc326d942689df28e30",
        "publisher_sha3_verified": true
      },
      {
        "filename": "bzip2-1.0.8.tar.gz",
        "url": "https://sourceware.org/pub/bzip2/bzip2-1.0.8.tar.gz",
        "bytes": 810029,
        "sha256": "ab5a03176ee106d3f0fa90e381da478ddae405918153cca248e682cd0c4a2269",
        "sha3_256": "34400e535a9018e93fc04f509811df340e8f9b48b06467b9c025400ac0a4898d",
        "publisher_sha3_verified": false
      }
    ]
  },
  "if_conversion_disabled": false,
  "applications": {
    "sqlite3": {
      "command": [
        "gcc",
        "-O2",
        "-g",
        "-fno-reorder-blocks-and-partition",
        "-Wl,--emit-relocs",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/sqlite-amalgamation-3540100/shell.c",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/sqlite-amalgamation-3540100/sqlite3.c",
        "-lpthread",
        "-ldl",
        "-lm",
        "-o",
        "/root/bolt-real-apps-20261119/apps/sqlite3"
      ],
      "sha256": "e5887ea7b676137734adb54fbf3ba098a8763d274d8380733418439a55609bca",
      "build_seconds": 34.73839449882507
    },
    "bzip2": {
      "command": [
        "gcc",
        "-O2",
        "-g",
        "-fno-reorder-blocks-and-partition",
        "-Wl,--emit-relocs",
        "-D_FILE_OFFSET_BITS=64",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/bzip2.c",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/blocksort.c",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/huffman.c",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/crctable.c",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/randtable.c",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/compress.c",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/decompress.c",
        "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/bzlib.c",
        "-o",
        "/root/bolt-real-apps-20261119/apps/bzip2"
      ],
      "sha256": "bf102baecd9440ab66fd40e12a8b8daca11f756cc13061a9f8fc8e355cab93e5",
      "build_seconds": 3.0257375575602055
    }
  },
  "bzip2_upstream_vectors": "3 compression and 3 decompression checks passed"
}
```

</details>

## environment.json

<details>
<summary>原生实验环境（/proc/cpuinfo 节选运行实验的逻辑 CPU 2）</summary>

```json
{
  "started_utc": "2026-11-30T14:59:56.221897+00:00",
  "platform": "Linux-5.4.0-216-generic-x86_64-with-glibc2.29",
  "proc_cpuinfo": "processor\t: 2\nvendor_id\t: GenuineIntel\ncpu family\t: 6\nmodel\t\t: 106\nmodel name\t: Intel(R) Xeon(R) Gold 6326 CPU @ 2.90GHz\nstepping\t: 6\nmicrocode\t: 0xd000404\ncpu MHz\t\t: 3004.672\ncache size\t: 24576 KB\nphysical id\t: 0\nsiblings\t: 32\ncore id\t\t: 2\ncpu cores\t: 16\napicid\t\t: 4\ninitial apicid\t: 4\nfpu\t\t: yes\nfpu_exception\t: yes\ncpuid level\t: 27\nwp\t\t: yes\nflags\t\t: fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush dts acpi mmx fxsr sse sse2 ss ht tm pbe syscall nx pdpe1gb rdtscp lm constant_tsc art arch_perfmon pebs bts rep_good nopl xtopology nonstop_tsc cpuid aperfmperf pni pclmulqdq dtes64 monitor ds_cpl vmx smx est tm2 ssse3 sdbg fma cx16 xtpr pdcm pcid dca sse4_1 sse4_2 x2apic movbe popcnt tsc_deadline_timer aes xsave avx f16c rdrand lahf_lm abm 3dnowprefetch cpuid_fault epb cat_l3 invpcid_single ssbd mba ibrs ibpb stibp ibrs_enhanced tpr_shadow vnmi flexpriority ept vpid ept_ad fsgsbase tsc_adjust bmi1 avx2 smep bmi2 erms invpcid cqm rdt_a avx512f avx512dq rdseed adx smap avx512ifma clflushopt clwb intel_pt avx512cd sha_ni avx512bw avx512vl xsaveopt xsavec xgetbv1 xsaves cqm_llc cqm_occup_llc cqm_mbm_total cqm_mbm_local wbnoinvd dtherm ida arat pln pts hwp hwp_act_window hwp_epp hwp_pkg_req avx512vbmi umip pku ospke avx512_vbmi2 gfni vaes vpclmulqdq avx512_vnni avx512_bitalg tme avx512_vpopcntdq rdpid md_clear pconfig flush_l1d arch_capabilities\nbugs\t\t: spectre_v1 spectre_v2 spec_store_bypass swapgs mmio_stale_data eibrs_pbrsb gds bhi\nbogomips\t: 5800.00\nclflush size\t: 64\ncache_alignment\t: 64\naddress sizes\t: 52 bits physical, 57 bits virtual\npower management:",
  "cpu": 2,
  "profile": "BOLT software instrumentation",
  "order_seed": 20261130,
  "trials": 21,
  "tool": {
    "/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt": {
      "sha256": "427c33ddbd4d8d624992ee45737508147eeb280d99dd10cfe118d55f2b07e6fe",
      "version": "LLVM (http://llvm.org/):\n  LLVM version 24.0.0git\n  Optimized build with assertions.\nBOLT revision 4a3723bda1a66665b8a6a2a9e3d2af3abddee256\n\n  Registered Targets:\n    x86    - 32-bit X86: Pentium-Pro and above\n    x86-64 - 64-bit X86: EM64T and AMD64\n"
    },
    "/root/bolt-1130.Q8ls0skS/payload/baseline/bin/llvm-bolt": {
      "sha256": "2015a765f0f69acba153cb36e77859b1bd62f51e9b72961919438afc2d414c18",
      "version": "LLVM (http://llvm.org/):\n  LLVM version 24.0.0git\n  Optimized build with assertions.\nBOLT revision 4a3723bda1a66665b8a6a2a9e3d2af3abddee256\n\n  Registered Targets:\n    x86    - 32-bit X86: Pentium-Pro and above\n    x86-64 - 64-bit X86: EM64T and AMD64\n"
    }
  },
  "shared_bolt_args": [
    "--reorder-blocks=ext-tsp",
    "--reorder-functions=cdsort",
    "--split-functions",
    "--split-all-cold",
    "--split-eh",
    "--icf=none",
    "--cmov-conversion",
    "--lite=0",
    "--no-threads",
    "--verify-cfg",
    "--bolt-info=0",
    "--use-gnu-stack",
    "--dyno-stats"
  ],
  "app_build": {
    "compiler": "gcc (Ubuntu 9.4.0-1ubuntu1~20.04.3) 9.4.0",
    "flags": [
      "-O2",
      "-g",
      "-fno-reorder-blocks-and-partition",
      "-Wl,--emit-relocs"
    ],
    "source_lock": {
      "download_date": "2026-11-19",
      "sources": [
        {
          "filename": "sqlite-amalgamation-3540100.zip",
          "url": "https://sqlite.org/2026/sqlite-amalgamation-3540100.zip",
          "bytes": 2990966,
          "sha256": "0a9c8e34352dad46006aa82836d5383bff9dc6bc9ce5a60553c05aa30e6ad1f9",
          "sha3_256": "92281c86e2957f9b9305890f9ac04204caa7b677cc868dc326d942689df28e30",
          "publisher_sha3_verified": true
        },
        {
          "filename": "bzip2-1.0.8.tar.gz",
          "url": "https://sourceware.org/pub/bzip2/bzip2-1.0.8.tar.gz",
          "bytes": 810029,
          "sha256": "ab5a03176ee106d3f0fa90e381da478ddae405918153cca248e682cd0c4a2269",
          "sha3_256": "34400e535a9018e93fc04f509811df340e8f9b48b06467b9c025400ac0a4898d",
          "publisher_sha3_verified": false
        }
      ]
    },
    "if_conversion_disabled": false,
    "applications": {
      "sqlite3": {
        "command": [
          "gcc",
          "-O2",
          "-g",
          "-fno-reorder-blocks-and-partition",
          "-Wl,--emit-relocs",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/sqlite-amalgamation-3540100/shell.c",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/sqlite-amalgamation-3540100/sqlite3.c",
          "-lpthread",
          "-ldl",
          "-lm",
          "-o",
          "/root/bolt-real-apps-20261119/apps/sqlite3"
        ],
        "sha256": "e5887ea7b676137734adb54fbf3ba098a8763d274d8380733418439a55609bca",
        "build_seconds": 34.73839449882507
      },
      "bzip2": {
        "command": [
          "gcc",
          "-O2",
          "-g",
          "-fno-reorder-blocks-and-partition",
          "-Wl,--emit-relocs",
          "-D_FILE_OFFSET_BITS=64",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/bzip2.c",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/blocksort.c",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/huffman.c",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/crctable.c",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/randtable.c",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/compress.c",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/decompress.c",
          "/root/bolt-real-apps-20261119/project/real-apps/sources/bzip2-1.0.8/bzlib.c",
          "-o",
          "/root/bolt-real-apps-20261119/apps/bzip2"
        ],
        "sha256": "bf102baecd9440ab66fd40e12a8b8daca11f756cc13061a9f8fc8e355cab93e5",
        "build_seconds": 3.0257375575602055
      }
    },
    "bzip2_upstream_vectors": "3 compression and 3 decompression checks passed"
  },
  "merge_fdata_sha256": "5642bb2a48fd3347d4e236a6d68d46347091e968a4feb0a090717158a84cdd4f",
  "python_version": "3.8.10",
  "timer": "monotonic perf_counter_ns; blocking waitpid; SIGALRM timeout; includes spawn and output"
}
```

</details>

## inputs.json

<details>
<summary>测试输入</summary>

```json
{
  "aggregate.sql": {
    "bytes": 4173,
    "sha256": "a74bc6fc8d17e53da02a88afff309644a8568e12248d88e05e27763c49d882c1"
  },
  "invalid.sql": {
    "bytes": 64,
    "sha256": "7b6491d08c87a9ebf0fc06d5d98d5221cc3f1dc798feaaf4cbcd683cf3f469df"
  },
  "join.sql": {
    "bytes": 3577,
    "sha256": "93c4480d124b189fe2edc8450d850759ccd5edc6d72aa9b4920c6d1224b406a5"
  },
  "test.bz2": {
    "bytes": 1856668,
    "sha256": "f22b3ced827871726411d24085ed3e417053e7cf0a4436d00165fd3697ec43f5"
  },
  "test.txt": {
    "bytes": 9582521,
    "sha256": "0c657666d819f261cc4007526ad57e1669de9949df7a8ea847aa284a2bf0ee52"
  },
  "train.bz2": {
    "bytes": 158386,
    "sha256": "b95d59c983fbb04e464ad56e65c475b897e6f7a83248dddf58a210f2edcfe0f0"
  },
  "train.sql": {
    "bytes": 7202,
    "sha256": "006156822728df172183254f90aeb0a1d7fe90b87804c25788c5a338b31e3098"
  },
  "train.txt": {
    "bytes": 814493,
    "sha256": "dda8a4bb08e89e72a10aa919d369523f797158c92ae2b8a179ce19e8f4e9cb2c"
  },
  "truncated.bz2": {
    "bytes": 4096,
    "sha256": "d4b27d8717da304592beb664165d4691542d4990a9f09049119efa0ed18cc572"
  }
}
```

</details>

## commands.jsonl

<details>
<summary>重写命令</summary>

```text
{"log": "sqlite3.instrument-0", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/sqlite3.instrumented-0", "--instrument", "--instrumentation-file=/root/bolt-1130.Q8ls0skS/native/sqlite3.train-0.fdata", "--instrumentation-file-append-pid=0", "--no-threads"]}
{"log": "sqlite3.stock", "argv": ["/root/bolt-1130.Q8ls0skS/payload/baseline/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/stock/sqlite3", "--data", "/root/bolt-1130.Q8ls0skS/native/sqlite3.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats"]}
{"log": "sqlite3.disabled", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/disabled/sqlite3", "--data", "/root/bolt-1130.Q8ls0skS/native/sqlite3.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats"]}
{"log": "sqlite3.uniform16", "argv": ["/root/bolt-1130.Q8ls0skS/payload/baseline/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/uniform16/sqlite3", "--data", "/root/bolt-1130.Q8ls0skS/native/sqlite3.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats", "--align-functions-max-bytes=16"]}
{"log": "sqlite3.uniform0", "argv": ["/root/bolt-1130.Q8ls0skS/payload/baseline/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/uniform0/sqlite3", "--data", "/root/bolt-1130.Q8ls0skS/native/sqlite3.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats", "--align-functions-max-bytes=0"]}
{"log": "sqlite3.cold", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/cold/sqlite3", "--data", "/root/bolt-1130.Q8ls0skS/native/sqlite3.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats", "--compact-cold-function-alignment"]}
{"log": "sqlite3.no_profile.off", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/sqlite3.no_profile.off", "--no-threads", "--bolt-info=0", "--lite=0"]}
{"log": "sqlite3.no_profile.on", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/sqlite3.no_profile.on", "--no-threads", "--bolt-info=0", "--lite=0", "--compact-cold-function-alignment"]}
{"log": "sqlite3.no_relocs.off", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/sqlite3.no_relocs.off", "--no-threads", "--bolt-info=0", "--lite=0", "--relocs=0", "--data", "/root/bolt-1130.Q8ls0skS/native/sqlite3.fdata"]}
{"log": "sqlite3.no_relocs.on", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/sqlite3.no_relocs.on", "--no-threads", "--bolt-info=0", "--lite=0", "--relocs=0", "--data", "/root/bolt-1130.Q8ls0skS/native/sqlite3.fdata", "--compact-cold-function-alignment"]}
{"log": "sqlite3.uniform0-with-cold", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/sqlite3", "-o", "/root/bolt-1130.Q8ls0skS/native/sqlite3.uniform0-with-cold", "--data", "/root/bolt-1130.Q8ls0skS/native/sqlite3.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats", "--align-functions-max-bytes=0", "--compact-cold-function-alignment"]}
{"log": "bzip2.instrument-0", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/bzip2.instrumented-0", "--instrument", "--instrumentation-file=/root/bolt-1130.Q8ls0skS/native/bzip2.train-0.fdata", "--instrumentation-file-append-pid=0", "--no-threads"]}
{"log": "bzip2.instrument-1", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/bzip2.instrumented-1", "--instrument", "--instrumentation-file=/root/bolt-1130.Q8ls0skS/native/bzip2.train-1.fdata", "--instrumentation-file-append-pid=0", "--no-threads"]}
{"log": "bzip2.stock", "argv": ["/root/bolt-1130.Q8ls0skS/payload/baseline/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/stock/bzip2", "--data", "/root/bolt-1130.Q8ls0skS/native/bzip2.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats"]}
{"log": "bzip2.disabled", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/disabled/bzip2", "--data", "/root/bolt-1130.Q8ls0skS/native/bzip2.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats"]}
{"log": "bzip2.uniform16", "argv": ["/root/bolt-1130.Q8ls0skS/payload/baseline/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/uniform16/bzip2", "--data", "/root/bolt-1130.Q8ls0skS/native/bzip2.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats", "--align-functions-max-bytes=16"]}
{"log": "bzip2.uniform0", "argv": ["/root/bolt-1130.Q8ls0skS/payload/baseline/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/uniform0/bzip2", "--data", "/root/bolt-1130.Q8ls0skS/native/bzip2.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats", "--align-functions-max-bytes=0"]}
{"log": "bzip2.cold", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/binaries/cold/bzip2", "--data", "/root/bolt-1130.Q8ls0skS/native/bzip2.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats", "--compact-cold-function-alignment"]}
{"log": "bzip2.no_profile.off", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/bzip2.no_profile.off", "--no-threads", "--bolt-info=0", "--lite=0"]}
{"log": "bzip2.no_profile.on", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/bzip2.no_profile.on", "--no-threads", "--bolt-info=0", "--lite=0", "--compact-cold-function-alignment"]}
{"log": "bzip2.no_relocs.off", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/bzip2.no_relocs.off", "--no-threads", "--bolt-info=0", "--lite=0", "--relocs=0", "--data", "/root/bolt-1130.Q8ls0skS/native/bzip2.fdata"]}
{"log": "bzip2.no_relocs.on", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/bzip2.no_relocs.on", "--no-threads", "--bolt-info=0", "--lite=0", "--relocs=0", "--data", "/root/bolt-1130.Q8ls0skS/native/bzip2.fdata", "--compact-cold-function-alignment"]}
{"log": "bzip2.uniform0-with-cold", "argv": ["/root/bolt-1130.Q8ls0skS/payload/patched/bin/llvm-bolt", "/root/bolt-1130.Q8ls0skS/workloads/prebuilt/bzip2", "-o", "/root/bolt-1130.Q8ls0skS/native/bzip2.uniform0-with-cold", "--data", "/root/bolt-1130.Q8ls0skS/native/bzip2.fdata", "--reorder-blocks=ext-tsp", "--reorder-functions=cdsort", "--split-functions", "--split-all-cold", "--split-eh", "--icf=none", "--cmov-conversion", "--lite=0", "--no-threads", "--verify-cfg", "--bolt-info=0", "--use-gnu-stack", "--dyno-stats", "--align-functions-max-bytes=0", "--compact-cold-function-alignment"]}
```

</details>

## layout.json

<details>
<summary>段布局</summary>

```json
{
  "sqlite3": {
    "profile_sha256": "5445fc8b2e23dc962028f8376cbbc8662c4f06efcdea568f52fa2963ed6bbb3f",
    "original_sha256": "e5887ea7b676137734adb54fbf3ba098a8763d274d8380733418439a55609bca",
    "stock": {
      "file_bytes": 4705488,
      "sha256": "6fd5b0da1f65f61bda13c901545393dae65988a964fc1407528e5b5f6768d4c6",
      "sections": {
        ".text": {
          "bytes": 267860,
          "sha256": "fd5611e9926b7b74e8c455a7fcc106fc0208fdce7a4d5b581a9c8f360cb6b3a2",
          "function_entry_symbols": 652,
          "entry_symbols_64b_aligned": 341,
          "entry_layout_sha256": "b57c854d785803922a12592a1fa24527c78c092c3379c5639f5968dab024bf22",
          "named_entry_layout_sha256": "75be75b6dd6762c61b6f2e8069d4944b7e3c9bc1cb17d7f3e723969e0342c0cb"
        },
        ".text.cold": {
          "bytes": 714620,
          "sha256": "fd2d227c01e27c9debe2a93baa281230a1c763a1bf670144fcf176562d8b0b30",
          "function_entry_symbols": 2000,
          "entry_symbols_64b_aligned": 997,
          "entry_layout_sha256": "8c2237794389ff6909f07bf94c841ef7d10e555cc79e3e2f47ea4ac304b4248d",
          "named_entry_layout_sha256": "c9c70613a2ca8f4cf823ddfaef402ce4f812ba932b5438a3e0d9990662f7387c"
        }
      }
    },
    "disabled": {
      "file_bytes": 4705488,
      "sha256": "6fd5b0da1f65f61bda13c901545393dae65988a964fc1407528e5b5f6768d4c6",
      "sections": {
        ".text": {
          "bytes": 267860,
          "sha256": "fd5611e9926b7b74e8c455a7fcc106fc0208fdce7a4d5b581a9c8f360cb6b3a2",
          "function_entry_symbols": 652,
          "entry_symbols_64b_aligned": 341,
          "entry_layout_sha256": "b57c854d785803922a12592a1fa24527c78c092c3379c5639f5968dab024bf22",
          "named_entry_layout_sha256": "75be75b6dd6762c61b6f2e8069d4944b7e3c9bc1cb17d7f3e723969e0342c0cb"
        },
        ".text.cold": {
          "bytes": 714620,
          "sha256": "fd2d227c01e27c9debe2a93baa281230a1c763a1bf670144fcf176562d8b0b30",
          "function_entry_symbols": 2000,
          "entry_symbols_64b_aligned": 997,
          "entry_layout_sha256": "8c2237794389ff6909f07bf94c841ef7d10e555cc79e3e2f47ea4ac304b4248d",
          "named_entry_layout_sha256": "c9c70613a2ca8f4cf823ddfaef402ce4f812ba932b5438a3e0d9990662f7387c"
        }
      }
    },
    "uniform16": {
      "file_bytes": 4705488,
      "sha256": "0589d7edea084cbdb00be48340f1e4c864be388488608bda97e6799ee65d0f69",
      "sections": {
        ".text": {
          "bytes": 263956,
          "sha256": "465b910a2d07f5382e6b7ffb3b468482c4ed91228298254d14c46822234b3b88",
          "function_entry_symbols": 652,
          "entry_symbols_64b_aligned": 179,
          "entry_layout_sha256": "4184425ea2a804207231c7c2c1cee0052e88ba2180f48f60ebaea8e9796a46b1",
          "named_entry_layout_sha256": "6551e1abe8395fdbaa7c5e550d589daa151082f3056693da4336d6b63cecc8bf"
        },
        ".text.cold": {
          "bytes": 703528,
          "sha256": "191acec9631680fd0488d16c00d1f21824735ddcad536bb9564da1f2167f13de",
          "function_entry_symbols": 2000,
          "entry_symbols_64b_aligned": 536,
          "entry_layout_sha256": "1a2dc7caf4e14df07206d5d28dd96ca34738f7cd1a16f1f103cf6ceb3ec26ed1",
          "named_entry_layout_sha256": "80bcca85d6a19633bfa933b95fbf637466771bcfea631592118e1126ca90de25"
        }
      }
    },
    "uniform0": {
      "file_bytes": 4705488,
      "sha256": "52e7ab11edf613c65e23d55e79304df9150297e4cfb3fe465c7c22c8ca4c04d6",
      "sections": {
        ".text": {
          "bytes": 262536,
          "sha256": "6a6f9d771d11ff9fc18c3167f218ccb5d344fd93e6eb962944e0eec55beb8ecf",
          "function_entry_symbols": 652,
          "entry_symbols_64b_aligned": 20,
          "entry_layout_sha256": "469043f9ca20d4f74c6044f9cd7d9fed2c497d06cc234fd5698b53053979c0cb",
          "named_entry_layout_sha256": "823af8e5f0f2c2e8d461fa5403837f2556c72500faad3444352e312360e6b0ae"
        },
        ".text.cold": {
          "bytes": 699486,
          "sha256": "534f277a7273a93179517d2eab94c4cce3270bdb0044176ad75399bd71e85608",
          "function_entry_symbols": 2000,
          "entry_symbols_64b_aligned": 55,
          "entry_layout_sha256": "b0a0b19b517a560833f2db47e24edd78a17839af46b214f3e15dcdac391ab9bf",
          "named_entry_layout_sha256": "db524f05fd815a02b1611e8ed53391f646c121fa51c78a9de75c3b42802ab1fa"
        }
      }
    },
    "cold": {
      "file_bytes": 4705488,
      "sha256": "6f02b3dca53a53cd8ef6b4ef6259d4b1440e3c8001aa30793f8dc990702992a3",
      "sections": {
        ".text": {
          "bytes": 267860,
          "sha256": "4d8b0c79ae113c22eb1c4dcff02b9d1b54d5e74d6756e7fa58dbd8907fc1c649",
          "function_entry_symbols": 652,
          "entry_symbols_64b_aligned": 341,
          "entry_layout_sha256": "b57c854d785803922a12592a1fa24527c78c092c3379c5639f5968dab024bf22",
          "named_entry_layout_sha256": "75be75b6dd6762c61b6f2e8069d4944b7e3c9bc1cb17d7f3e723969e0342c0cb"
        },
        ".text.cold": {
          "bytes": 699486,
          "sha256": "43057851328a733c1eabf713797363390f88e7d741dd35fb3a385631cd5560d5",
          "function_entry_symbols": 2000,
          "entry_symbols_64b_aligned": 55,
          "entry_layout_sha256": "b0a0b19b517a560833f2db47e24edd78a17839af46b214f3e15dcdac391ab9bf",
          "named_entry_layout_sha256": "db524f05fd815a02b1611e8ed53391f646c121fa51c78a9de75c3b42802ab1fa"
        }
      }
    }
  },
  "bzip2": {
    "profile_sha256": "0fc10611739ecabd6db5c8610f6e7ff3ec18e32cb5decc3c9f5554a57321cd5c",
    "original_sha256": "bf102baecd9440ab66fd40e12a8b8daca11f756cc13061a9f8fc8e355cab93e5",
    "stock": {
      "file_bytes": 4221312,
      "sha256": "63e072dc6154d5d7aa5d30215c765c24cf174b39014f5a952b67987c17ab40f6",
      "sections": {
        ".text": {
          "bytes": 38392,
          "sha256": "ce0eca12cae333020510030abe42fa25c15672a0edf7e512e7896399c81ef137",
          "function_entry_symbols": 42,
          "entry_symbols_64b_aligned": 23,
          "entry_layout_sha256": "179152d92b4faaf4bf352c1db61c327a1620a3225ff9e41546a4fdb950f5da18",
          "named_entry_layout_sha256": "f7e7281be6e8ea882d922d553c637640b4946d751c86c898080c826ef7c6962e"
        },
        ".text.cold": {
          "bytes": 24555,
          "sha256": "60c2e09ee4f591c302351e05162b743e46d4ff3e52673ca6ec62e2ec978491bb",
          "function_entry_symbols": 66,
          "entry_symbols_64b_aligned": 37,
          "entry_layout_sha256": "c57167bb39a39455dd66ebcbef8b8ab69e738ed274b63b7e4857dbbf91187d73",
          "named_entry_layout_sha256": "9049253dba384dc8ee7f4166bf1ddb869c578c09fbd13f6e99759ae985c5f43d"
        }
      }
    },
    "disabled": {
      "file_bytes": 4221312,
      "sha256": "63e072dc6154d5d7aa5d30215c765c24cf174b39014f5a952b67987c17ab40f6",
      "sections": {
        ".text": {
          "bytes": 38392,
          "sha256": "ce0eca12cae333020510030abe42fa25c15672a0edf7e512e7896399c81ef137",
          "function_entry_symbols": 42,
          "entry_symbols_64b_aligned": 23,
          "entry_layout_sha256": "179152d92b4faaf4bf352c1db61c327a1620a3225ff9e41546a4fdb950f5da18",
          "named_entry_layout_sha256": "f7e7281be6e8ea882d922d553c637640b4946d751c86c898080c826ef7c6962e"
        },
        ".text.cold": {
          "bytes": 24555,
          "sha256": "60c2e09ee4f591c302351e05162b743e46d4ff3e52673ca6ec62e2ec978491bb",
          "function_entry_symbols": 66,
          "entry_symbols_64b_aligned": 37,
          "entry_layout_sha256": "c57167bb39a39455dd66ebcbef8b8ab69e738ed274b63b7e4857dbbf91187d73",
          "named_entry_layout_sha256": "9049253dba384dc8ee7f4166bf1ddb869c578c09fbd13f6e99759ae985c5f43d"
        }
      }
    },
    "uniform16": {
      "file_bytes": 4221312,
      "sha256": "4ec7e05ca0b6f03987004d0b566ed06921be68f5edf58ea28323da41f27ada4b",
      "sections": {
        ".text": {
          "bytes": 38078,
          "sha256": "9739f9d4ae1a6e93d61e6403360202bacf483f371f7fa01fc5d9d9afefab05de",
          "function_entry_symbols": 42,
          "entry_symbols_64b_aligned": 12,
          "entry_layout_sha256": "808b6de8ac383b6039886ddf9e6886eb7b4b8c986312b55e25551346f3224d41",
          "named_entry_layout_sha256": "8eeefc8102edb704cdefe3d60839ca2b5ce509e1e7270c58feab6b9ec0ed7a38"
        },
        ".text.cold": {
          "bytes": 24171,
          "sha256": "07ee9a28decb0ecba1909dd7ef42b72b44455d4fc1f7f1c25306d282cba3ef3b",
          "function_entry_symbols": 66,
          "entry_symbols_64b_aligned": 20,
          "entry_layout_sha256": "3fe0e861df7d85a604bf7c426147a42169244461c504da26694347c2d380271b",
          "named_entry_layout_sha256": "a9d8b6822df99170ef2a2f331995d6e33becbd72f2e9d07a86d3fbbd8a39f62f"
        }
      }
    },
    "uniform0": {
      "file_bytes": 4221312,
      "sha256": "308701df18557ea3a257469f6a69c0bfe6fd45346a54a83b94d01775dae35716",
      "sections": {
        ".text": {
          "bytes": 38026,
          "sha256": "44fe48ea5ab01414f401646159c913ca17bc8f33ddf679281e7b51930f1883b6",
          "function_entry_symbols": 42,
          "entry_symbols_64b_aligned": 3,
          "entry_layout_sha256": "fcd9ac65a0b2717d76180d875bd9e923831f6b041acdec3a1d47c4b6c76b332a",
          "named_entry_layout_sha256": "24b6c3ef9ba90133c1bf75730e8e363538cdb81c57b198ec9ba029676818949e"
        },
        ".text.cold": {
          "bytes": 24049,
          "sha256": "38082ecede6c7d1b487191e0302b6c99d74cecd585aed8e93cb745679f840a11",
          "function_entry_symbols": 66,
          "entry_symbols_64b_aligned": 1,
          "entry_layout_sha256": "0ce66b5bad9fed96bf16c6566234185103d3dea760a889b6c6c183a6a9b41495",
          "named_entry_layout_sha256": "5025b68aba0e1175cc07c8b50846db818e17a8d583893e2bd78aa820c1eb756f"
        }
      }
    },
    "cold": {
      "file_bytes": 4221312,
      "sha256": "1381640a3f686bbf89d96ca12221d3ede01b413ae971239050b7e39dbd1a2e21",
      "sections": {
        ".text": {
          "bytes": 38392,
          "sha256": "7142bd0f77b72deff0aa4775bd1af890e6dfbf054e4b19fa8964b3bf2a4dc509",
          "function_entry_symbols": 42,
          "entry_symbols_64b_aligned": 23,
          "entry_layout_sha256": "179152d92b4faaf4bf352c1db61c327a1620a3225ff9e41546a4fdb950f5da18",
          "named_entry_layout_sha256": "f7e7281be6e8ea882d922d553c637640b4946d751c86c898080c826ef7c6962e"
        },
        ".text.cold": {
          "bytes": 24049,
          "sha256": "40aa68af8222feebe35ea6586e86b76ae3923623083c5df9b097dea6e75f1561",
          "function_entry_symbols": 66,
          "entry_symbols_64b_aligned": 1,
          "entry_layout_sha256": "0ce66b5bad9fed96bf16c6566234185103d3dea760a889b6c6c183a6a9b41495",
          "named_entry_layout_sha256": "5025b68aba0e1175cc07c8b50846db818e17a8d583893e2bd78aa820c1eb756f"
        }
      }
    }
  }
}
```

</details>

## correctness.json

<details>
<summary>程序输出对照</summary>

```json
{
  "comparisons_passed": 30,
  "reference": {
    "sqlite-aggregate": {
      "exit": 0,
      "stdout_sha256": "6e6045ac9fa1e0600e2aa5a53ffcf2acc9fb586d81551febdc7e711c1e55ffc2",
      "stderr_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "stdout_bytes": 207103,
      "stderr_bytes": 0
    },
    "sqlite-join": {
      "exit": 0,
      "stdout_sha256": "7605d045941870bcc0aa4850d4824608ec417d53294567e9513f0cdbe8b57864",
      "stderr_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "stdout_bytes": 521,
      "stderr_bytes": 0
    },
    "bzip2-compress": {
      "exit": 0,
      "stdout_sha256": "f22b3ced827871726411d24085ed3e417053e7cf0a4436d00165fd3697ec43f5",
      "stderr_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "stdout_bytes": 1856668,
      "stderr_bytes": 0
    },
    "bzip2-decompress": {
      "exit": 0,
      "stdout_sha256": "0c657666d819f261cc4007526ad57e1669de9949df7a8ea847aa284a2bf0ee52",
      "stderr_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "stdout_bytes": 9582521,
      "stderr_bytes": 0
    },
    "sqlite-constraint": {
      "exit": 1,
      "stdout_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "stderr_sha256": "7715e6134135521d12885f85072f07fea7ca069e4c4da7071bbbf68629e2e9e7",
      "stdout_bytes": 0,
      "stderr_bytes": 49
    },
    "bzip2-truncated": {
      "exit": 2,
      "stdout_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "stderr_sha256": "ccfe80b077916747e48b20e285795e7ae159d4159b972b6f2a363968ee8f8a38",
      "stdout_bytes": 0,
      "stderr_bytes": 421
    }
  },
  "variants": [
    "stock",
    "disabled",
    "uniform16",
    "uniform0",
    "cold"
  ]
}
```

</details>

## guards.json

<details>
<summary>未触发优化时的整文件检查</summary>

```json
{
  "sqlite3": {
    "flag_off_matches_stock": true,
    "hot_bytes_same": true,
    "hot_named_entry_layout_same": true,
    "cold_bytes_saved": 15134,
    "no_profile_matches_off": true,
    "no_relocs_matches_off": true,
    "zero_optional_budget_matches_uniform0": true
  },
  "bzip2": {
    "flag_off_matches_stock": true,
    "hot_bytes_same": true,
    "hot_named_entry_layout_same": true,
    "cold_bytes_saved": 506,
    "no_profile_matches_off": true,
    "no_relocs_matches_off": true,
    "zero_optional_budget_matches_uniform0": true
  }
}
```

</details>

## summary.json

<details>
<summary>运行时间统计</summary>

```json
{
  "sqlite-aggregate": {
    "samples_per_variant": 21,
    "median_ns": {
      "stock": 1445172092,
      "uniform16": 1440127174,
      "uniform0": 1438399330,
      "cold": 1443620053
    },
    "stock_over_cold": {
      "median": 1.0010825437221766,
      "bootstrap_95ci": [
        0.9993170664455021,
        1.0022873521571367
      ]
    }
  },
  "sqlite-join": {
    "samples_per_variant": 21,
    "median_ns": {
      "stock": 777077436,
      "uniform16": 776789289,
      "uniform0": 773269786,
      "cold": 775961981
    },
    "stock_over_cold": {
      "median": 1.0004786819588556,
      "bootstrap_95ci": [
        0.9970385585166962,
        1.0026144560050485
      ]
    }
  },
  "bzip2-compress": {
    "samples_per_variant": 21,
    "median_ns": {
      "stock": 671915595,
      "uniform16": 672983135,
      "uniform0": 672598613,
      "cold": 672083182
    },
    "stock_over_cold": {
      "median": 0.9999227604807777,
      "bootstrap_95ci": [
        0.9979481804261026,
        1.001169216974554
      ]
    }
  },
  "bzip2-decompress": {
    "samples_per_variant": 21,
    "median_ns": {
      "stock": 282783273,
      "uniform16": 279477927,
      "uniform0": 278557751,
      "cold": 282837866
    },
    "stock_over_cold": {
      "median": 0.9981975775512256,
      "bootstrap_95ci": [
        0.9929797545251506,
        1.0029212437307191
      ]
    }
  }
}
```

</details>

## lit.log

<details>
<summary>定向回归测试（本机路径已简写）</summary>

```text
-- Testing: 1 tests, 1 workers --
PASS: BOLT cold function alignment :: compact-cold-function-alignment.s (1 of 1)
Exit Code: 0

Command Output (stdout):
--
# RUN: at line 4
llvm-mc -triple=x86_64-unknown-linux -filetype=obj <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.o
# executed command: llvm-mc -triple=x86_64-unknown-linux -filetype=obj <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.o
# RUN: at line 5
link_fdata <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.fdata
# executed command: link_fdata <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.fdata
# RUN: at line 6
clang --target=x86_64-unknown-linux-gnu  -nostdlib -no-pie -fuse-ld=lld -Wl,-q <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.o -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe
# executed command: clang --target=x86_64-unknown-linux-gnu -nostdlib -no-pie -fuse-ld=lld -Wl,-q <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.o -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe
# RUN: at line 7
echo '--no-threads --bolt-info=0 --lite=0 --reorder-blocks=ext-tsp --reorder-functions=cdsort --split-functions --split-all-cold --align-functions=64 --align-functions-max-bytes=63 --use-compact-aligner=0' > <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.opts
# executed command: echo '--no-threads --bolt-info=0 --lite=0 --reorder-blocks=ext-tsp --reorder-functions=cdsort --split-functions --split-all-cold --align-functions=64 --align-functions-max-bytes=63 --use-compact-aligner=0'
# RUN: at line 8
llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe @<workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.opts --data <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.fdata -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.off
# executed command: llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe @<workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.opts --data <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.fdata -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.off
# .---command stdout------------
# | BOLT-INFO: Target architecture: x86_64
# | BOLT-INFO: BOLT version: 4a3723bda1a66665b8a6a2a9e3d2af3abddee256
# | BOLT-INFO: first alloc address is 0x200000
# | BOLT-INFO: creating new program header table at address 0x400000, offset 0x200000
# | BOLT-INFO: enabling relocation mode
# | BOLT-INFO: static input executable detected
# | BOLT-INFO: pre-processing profile using branch profile reader
# | BOLT-INFO: 3 out of 5 functions in the binary (60.0%) have non-empty execution profile
# | BOLT-INFO: profile for 1 objects was ignored
# | BOLT-INFO: profile quality metrics for the hottest 3 functions (reporting top 5% values): function CFG discontinuity 0.00%; call graph flow conservation gap 100.00%; CFG flow conservation gap 0.00% (weighted) 0.00% (worst); exception handling usage 0.00% (of total BBEC) 0.00% (of total InvokeEC)
# | BOLT-INFO: basic block reordering modified layout of 0 functions (0.00% of profiled, 0.00% of total)
# | BOLT-INFO: splitting separates 18 hot bytes from 12 cold bytes (60.00% of split functions is hot).
# | BOLT-INFO: 0 Functions were reordered by LoopInversionPass
# | BOLT-INFO: padding code to 0x800000 to accommodate hot text
# | BOLT-INFO: setting __hot_start to 0x600000
# | BOLT-INFO: setting __hot_end to 0x600089
# `-----------------------------
# RUN: at line 9
llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe @<workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.opts --data <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.fdata --compact-cold-function-alignment -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.on
# executed command: llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe @<workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.opts --data <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.fdata --compact-cold-function-alignment -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.on
# .---command stdout------------
# | BOLT-INFO: Target architecture: x86_64
# | BOLT-INFO: BOLT version: 4a3723bda1a66665b8a6a2a9e3d2af3abddee256
# | BOLT-INFO: first alloc address is 0x200000
# | BOLT-INFO: creating new program header table at address 0x400000, offset 0x200000
# | BOLT-INFO: enabling relocation mode
# | BOLT-INFO: static input executable detected
# | BOLT-INFO: pre-processing profile using branch profile reader
# | BOLT-INFO: 3 out of 5 functions in the binary (60.0%) have non-empty execution profile
# | BOLT-INFO: profile for 1 objects was ignored
# | BOLT-INFO: profile quality metrics for the hottest 3 functions (reporting top 5% values): function CFG discontinuity 0.00%; call graph flow conservation gap 100.00%; CFG flow conservation gap 0.00% (weighted) 0.00% (worst); exception handling usage 0.00% (of total BBEC) 0.00% (of total InvokeEC)
# | BOLT-INFO: basic block reordering modified layout of 0 functions (0.00% of profiled, 0.00% of total)
# | BOLT-INFO: splitting separates 18 hot bytes from 12 cold bytes (60.00% of split functions is hot).
# | BOLT-INFO: 0 Functions were reordered by LoopInversionPass
# | BOLT-INFO: padding code to 0x800000 to accommodate hot text
# | BOLT-INFO: setting __hot_start to 0x600000
# | BOLT-INFO: setting __hot_end to 0x600089
# `-----------------------------
# RUN: at line 10
llvm-nm -n --format=posix <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.off | FileCheck <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s --check-prefix=OFF
# executed command: llvm-nm -n --format=posix <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.off
# executed command: FileCheck <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s --check-prefix=OFF
# RUN: at line 11
llvm-nm -n --format=posix <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.on | FileCheck <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s --check-prefix=ON
# executed command: llvm-nm -n --format=posix <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.on
# executed command: FileCheck <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s --check-prefix=ON
# RUN: at line 12
echo _start > <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.order
# executed command: echo _start
# RUN: at line 13
llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe --bolt-info=0 --reorder-functions=user --function-order <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.order -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile
# executed command: llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe --bolt-info=0 --reorder-functions=user --function-order <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.order -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile
# .---command stdout------------
# | BOLT-INFO: Target architecture: x86_64
# | BOLT-INFO: BOLT version: 4a3723bda1a66665b8a6a2a9e3d2af3abddee256
# | BOLT-INFO: first alloc address is 0x200000
# | BOLT-INFO: creating new program header table at address 0x400000, offset 0x200000
# | BOLT-INFO: enabling relocation mode
# | BOLT-INFO: static input executable detected
# | BOLT-INFO: enabling lite mode
# | BOLT-INFO: 0 out of 5 functions in the binary (0.0%) have non-empty execution profile
# | BOLT-INFO: 1 functions pinned by order file, remaining functions will be ordered by algorithm
# | BOLT-INFO: padding code to 0x800000 to accommodate hot text
# | BOLT-INFO: setting __hot_start to 0x600000
# | BOLT-INFO: setting __hot_end to 0x600014
# `-----------------------------
# RUN: at line 14
llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe --bolt-info=0 --reorder-functions=user --function-order <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.order --compact-cold-function-alignment -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile.on
# executed command: llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe --bolt-info=0 --reorder-functions=user --function-order <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.order --compact-cold-function-alignment -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile.on
# .---command stdout------------
# | BOLT-INFO: Target architecture: x86_64
# | BOLT-INFO: BOLT version: 4a3723bda1a66665b8a6a2a9e3d2af3abddee256
# | BOLT-INFO: first alloc address is 0x200000
# | BOLT-INFO: creating new program header table at address 0x400000, offset 0x200000
# | BOLT-INFO: enabling relocation mode
# | BOLT-INFO: static input executable detected
# | BOLT-INFO: enabling lite mode
# | BOLT-INFO: 0 out of 5 functions in the binary (0.0%) have non-empty execution profile
# | BOLT-INFO: 1 functions pinned by order file, remaining functions will be ordered by algorithm
# | BOLT-INFO: padding code to 0x800000 to accommodate hot text
# | BOLT-INFO: setting __hot_start to 0x600000
# | BOLT-INFO: setting __hot_end to 0x600014
# `-----------------------------
# RUN: at line 15
llvm-objdump -h <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile | FileCheck <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s --check-prefix=SECTION
# executed command: llvm-objdump -h <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile
# executed command: FileCheck <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s --check-prefix=SECTION
# RUN: at line 16
cmp <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile.on
# executed command: cmp <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.noprofile.on
# RUN: at line 19
link_fdata <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.fdata ALL
# executed command: link_fdata <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.fdata ALL
# RUN: at line 20
llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe @<workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.opts --data <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.fdata -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.off
# executed command: llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe @<workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.opts --data <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.fdata -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.off
# .---command stdout------------
# | BOLT-INFO: Target architecture: x86_64
# | BOLT-INFO: BOLT version: 4a3723bda1a66665b8a6a2a9e3d2af3abddee256
# | BOLT-INFO: first alloc address is 0x200000
# | BOLT-INFO: creating new program header table at address 0x400000, offset 0x200000
# | BOLT-INFO: enabling relocation mode
# | BOLT-INFO: static input executable detected
# | BOLT-INFO: pre-processing profile using branch profile reader
# | BOLT-INFO: 5 out of 5 functions in the binary (100.0%) have non-empty execution profile
# | BOLT-INFO: profile for 1 objects was ignored
# | BOLT-INFO: profile quality metrics for the hottest 5 functions (reporting top 5% values): function CFG discontinuity 0.00%; call graph flow conservation gap 100.00%; CFG flow conservation gap 0.00% (weighted) 0.00% (worst); exception handling usage 0.00% (of total BBEC) 0.00% (of total InvokeEC)
# | BOLT-INFO: basic block reordering modified layout of 0 functions (0.00% of profiled, 0.00% of total)
# | BOLT-INFO: 0 Functions were reordered by LoopInversionPass
# | BOLT-INFO: padding code to 0x800000 to accommodate hot text
# | BOLT-INFO: setting __hot_start to 0x600000
# | BOLT-INFO: setting __hot_end to 0x60010b
# `-----------------------------
# RUN: at line 21
llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe @<workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.opts --data <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.fdata --compact-cold-function-alignment -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.on
# executed command: llvm-bolt <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.exe @<workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.opts --data <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.fdata --compact-cold-function-alignment -o <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.on
# .---command stdout------------
# | BOLT-INFO: Target architecture: x86_64
# | BOLT-INFO: BOLT version: 4a3723bda1a66665b8a6a2a9e3d2af3abddee256
# | BOLT-INFO: first alloc address is 0x200000
# | BOLT-INFO: creating new program header table at address 0x400000, offset 0x200000
# | BOLT-INFO: enabling relocation mode
# | BOLT-INFO: static input executable detected
# | BOLT-INFO: pre-processing profile using branch profile reader
# | BOLT-INFO: 5 out of 5 functions in the binary (100.0%) have non-empty execution profile
# | BOLT-INFO: profile for 1 objects was ignored
# | BOLT-INFO: profile quality metrics for the hottest 5 functions (reporting top 5% values): function CFG discontinuity 0.00%; call graph flow conservation gap 100.00%; CFG flow conservation gap 0.00% (weighted) 0.00% (worst); exception handling usage 0.00% (of total BBEC) 0.00% (of total InvokeEC)
# | BOLT-INFO: basic block reordering modified layout of 0 functions (0.00% of profiled, 0.00% of total)
# | BOLT-INFO: 0 Functions were reordered by LoopInversionPass
# | BOLT-INFO: padding code to 0x800000 to accommodate hot text
# | BOLT-INFO: setting __hot_start to 0x600000
# | BOLT-INFO: setting __hot_end to 0x60010b
# `-----------------------------
# RUN: at line 22
llvm-objdump -h <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.off | FileCheck <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s --check-prefix=ALLSECTIONS
# executed command: llvm-objdump -h <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.off
# executed command: FileCheck <workspace>/tmp/bolt/verify-20261130/lit-driver/tests/compact-cold-function-alignment.s --check-prefix=ALLSECTIONS
# RUN: at line 23
cmp <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.off <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.on
# executed command: cmp <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.off <workspace>/tmp/bolt/verify-20261130/lit-driver/out/Output/compact-cold-function-alignment.s.tmp.all.on

--

********************

Testing Time: 1.90s

Total Discovered Tests: 1
  Passed: 1 (100.00%)
```

</details>

## docker.log

<details>
<summary>镜像默认测试</summary>

```text
sqlite3 {'stock': {'.text': 267860, '.text.cold': 714620}, 'disabled': {'.text': 267860, '.text.cold': 714620}, 'uniform16': {'.text': 263956, '.text.cold': 703528}, 'uniform0': {'.text': 262536, '.text.cold': 699486}, 'cold': {'.text': 267860, '.text.cold': 699486}}
bzip2 {'stock': {'.text': 38392, '.text.cold': 24555}, 'disabled': {'.text': 38392, '.text.cold': 24555}, 'uniform16': {'.text': 38078, '.text.cold': 24171}, 'uniform0': {'.text': 38026, '.text.cold': 24049}, 'cold': {'.text': 38392, '.text.cold': 24049}}
All correctness checks passed
```

</details>
