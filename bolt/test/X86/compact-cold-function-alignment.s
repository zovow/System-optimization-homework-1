## Use two six-byte cold fragments and two six-byte whole functions.
## An unrestricted 64-byte alignment budget makes their gaps predictable.
# REQUIRES: system-linux
# RUN: llvm-mc -triple=x86_64-unknown-linux -filetype=obj %s -o %t.o
# RUN: link_fdata %s %t.o %t.fdata
# RUN: %clang %cflags -nostdlib -no-pie -fuse-ld=lld -Wl,-q %t.o -o %t.exe
# RUN: echo '--no-threads --bolt-info=0 --lite=0 --reorder-blocks=ext-tsp --reorder-functions=cdsort --split-functions --split-all-cold --align-functions=64 --align-functions-max-bytes=63 --use-compact-aligner=0' > %t.opts
# RUN: llvm-bolt %t.exe @%t.opts --data %t.fdata -o %t.off
# RUN: llvm-bolt %t.exe @%t.opts --data %t.fdata --compact-cold-function-alignment -o %t.on
# RUN: llvm-nm -n --format=posix %t.off | FileCheck %s --check-prefix=OFF
# RUN: llvm-nm -n --format=posix %t.on | FileCheck %s --check-prefix=ON
# RUN: echo _start > %t.order
# RUN: llvm-bolt %t.exe --bolt-info=0 --reorder-functions=user --function-order %t.order -o %t.noprofile
# RUN: llvm-bolt %t.exe --bolt-info=0 --reorder-functions=user --function-order %t.order --compact-cold-function-alignment -o %t.noprofile.on
# RUN: llvm-objdump -h %t.noprofile | FileCheck %s --check-prefix=SECTION
# RUN: cmp %t.noprofile %t.noprofile.on
## A synthetic profile covers both branch directions and every function.
## With no cold output code, the same options must yield the same ELF.
# RUN: link_fdata %s %t.o %t.all.fdata ALL
# RUN: llvm-bolt %t.exe @%t.opts --data %t.all.fdata -o %t.all.off
# RUN: llvm-bolt %t.exe @%t.opts --data %t.all.fdata --compact-cold-function-alignment -o %t.all.on
# RUN: llvm-objdump -h %t.all.off | FileCheck %s --check-prefix=ALLSECTIONS
# RUN: cmp %t.all.off %t.all.on

# OFF: hot.cold.0 t [[#%x,BASE:]] 6
# OFF: hot_two.cold.0 t [[#BASE + 64]] 6
# OFF: cold_one T [[#BASE + 128]] 6
# OFF: cold_two T [[#BASE + 192]] 6
# ON: hot.cold.0 t [[#%x,BASE:]] 6
# ON: hot_two.cold.0 t [[#BASE + 6]] 6
# ON: cold_one T [[#BASE + 12]] 6
# ON: cold_two T [[#BASE + 18]] 6
# SECTION: .text.cold
# ALLSECTIONS: Idx Name
# ALLSECTIONS-NOT: .text.cold

  .text
  .globl _start
  .type _start,@function
_start:
# FDATA: 0 [unknown] 0 1 _start 0 0 100
# ALL: 0 [unknown] 0 1 _start 0 0 100
  xorl %edi, %edi
Lcall:
  call hot
# FDATA: 1 _start #Lcall# 1 hot 0 0 100
# ALL: 1 _start #Lcall# 1 hot 0 0 100
Lcall2:
  call hot_two
# FDATA: 1 _start #Lcall2# 1 hot_two 0 0 100
# ALL: 1 _start #Lcall2# 1 hot_two 0 0 100
  movl $60, %eax
  syscall
  .size _start, .-_start

  .globl hot
  .type hot,@function
hot:
  testl %edi, %edi
Lbr:
  jne Lrare
Lfallthrough:
# FDATA: 1 hot #Lbr# 1 hot #Lfallthrough# 0 100
# ALL: 1 hot #Lbr# 1 hot #Lfallthrough# 0 50
# ALL: 1 hot #Lbr# 1 hot #Lrare# 0 50
  retq
Lrare:
  movl $5, %eax
  retq
  .size hot, .-hot

  .globl hot_two
  .type hot_two,@function
hot_two:
  testl %edi, %edi
Lbr2:
  jne Lrare2
Lfallthrough2:
# FDATA: 1 hot_two #Lbr2# 1 hot_two #Lfallthrough2# 0 100
# ALL: 1 hot_two #Lbr2# 1 hot_two #Lfallthrough2# 0 50
# ALL: 1 hot_two #Lbr2# 1 hot_two #Lrare2# 0 50
  retq
Lrare2:
  movl $3, %eax
  retq
  .size hot_two, .-hot_two

  .globl cold_one
  .type cold_one,@function
cold_one:
  movl $1, %eax
  retq
  .size cold_one, .-cold_one

  .globl cold_two
  .type cold_two,@function
cold_two:
  movl $2, %eax
  retq
  .size cold_two, .-cold_two

  .data
  .quad hot, cold_one, cold_two
# ALL: 0 [unknown] 0 1 cold_one 0 0 100
# ALL: 0 [unknown] 0 1 cold_two 0 0 100
