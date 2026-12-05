## 微机原理第 6 章 · 输入输出和中断技术 {#micro-6}

先分清传送方式的参与者。再沿着中断类型号、向量表、服务程序入口追踪。画接口时分别核对地址译码与读写选通。

本章题目　[填空 1](#c6f01) · [填空 2](#c6f02) · [填空 4](#c6f04) · [填空 5](#c6f05) · [简答 2](#c6s02) · [简答 3](#c6s03) · [简答 4](#c6s04) · [简答 5](#c6s05) · [简答 6](#c6s06)

### 填空 1 · 处理器效率最高的传送方式 {#c6f01}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 13 页</p>

::: {.question}
**题目**

主机与 I/O 设备进行数据传送时，处理器效率最高的传送方式是（　）。
:::

<details class="answer">
<summary>展开解答</summary>

DMA。DMA控制器完成外设与内存之间的数据搬运，CPU不必逐字节执行IN/MOV。这里比较CPU参与程度，不代表DMA在任何长度、任何设备上总耗时都最短。

</details>

### 填空 2 · INT 21H的向量位置 {#c6f02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 13 页</p>

::: {.question}
**题目**

中断 21H 的中断向量放在从地址（　）开始的 4 个内存单元中。
:::

<details class="answer">
<summary>展开解答</summary>

实模式向量入口地址=类型号×4=21H×4=84H，所以存放在00084H～00087H。低地址的字存IP，高地址的字存CS。

</details>

### 填空 4 · 禁止INTR {#c6f04}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 14 页</p>

::: {.question}
**题目**

若禁止 8086 对 INTR 中断进行响应，应该把 IF 标志位设置为（　）。
:::

<details class="answer">
<summary>展开解答</summary>

IF=0，可执行CLI。IF只屏蔽可屏蔽外中断，不屏蔽NMI，也不阻止软件INT指令执行。

</details>

### 填空 5 · 60H中断向量 {#c6f05}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 14 页</p>

::: {.question}
**题目**

要设置中断类型 60H 的中断向量，应该把中断向量的段地址放入内存地址为（　）的字单元中，偏移地址放入内存地址为（　）的字单元中。
:::

<details class="answer">
<summary>展开解答</summary>

4×60H=180H，IP放00180H的字单元，CS放00182H的字单元。题目先问段地址、再问偏移，因此依次填00182H、00180H，不能只按记忆顺序填反。

**顺序复核。** 向量表先存 IP 字、再存 CS 字。题目先问段地址，所以先填 `00182H`，再填 `00180H`。

</details>

### 简答 2 · 四种传送方式 {#c6s02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 14 页</p>

::: {.question}
**题目**

试比较 4 种基本输入输出方式的特点。
:::

<details class="answer">
<summary>展开解答</summary>

无条件传送：设备始终按约定就绪，CPU直接读写，实现简单但适用条件严格。查询传送：CPU反复读状态再传数据，容易实现但等待占CPU。中断传送：设备就绪后请求服务，CPU平时可处理别的任务，但有中断进入/返回开销。DMA：大批量数据由控制器直接搬运，CPU只负责初始化和完成处理，适合块传送，硬件较复杂。

</details>

### 简答 3 · 如何确定硬件中断入口 {#c6s03}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 14 页</p>

::: {.question}
**题目**

8086/8088 系统如何确定硬件中断服务程序的入口地址？
:::

<details class="answer">
<summary>展开解答</summary>

INTR由中断控制器在CPU中断响应周期提供8位类型号n；CPU查实模式向量表物理地址4n，取[4n]为IP、[4n+2]为CS。NMI类型号固定为2，对应00008H～0000BH。向量中保存的是入口段值及偏移，不是在4n位置直接执行中断程序。

</details>

### 简答 4 · 可屏蔽与非屏蔽中断 {#c6s04}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 14 页</p>

::: {.question}
**题目**

简述可屏蔽中断和非屏蔽中断的区别。
:::

<details class="answer">
<summary>展开解答</summary>

INTR为电平请求，受IF控制，类型号通常由外部中断控制器提供；NMI由上升沿触发、不受IF控制，类型号固定为2。非屏蔽强调不受IF屏蔽，不等于任何时刻无条件打断任意总线操作。

</details>

### 简答 5 · 8088可屏蔽中断处理过程 {#c6s05}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 14 页</p>

::: {.question}
**题目**

说明 8088 可屏蔽中断的处理过程。
:::

<details class="answer">
<summary>展开解答</summary>

CPU在允许响应的指令边界检测INTR且IF=1，发出两个中断响应周期；通常第二个周期取得类型号。随后保存FLAGS，清IF、TF，压入返回CS、IP，通过向量表装入新CS:IP，进入中断服务。软件保护所用寄存器、处理设备、按要求发EOI、恢复现场，最后IRET恢复IP、CS与原FLAGS。被压栈的返回IP指向应继续执行的位置。

</details>

### 简答 6 · 响应INTR的条件 {#c6s06}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 14 页</p>

::: {.question}
**题目**

CPU 满足什么条件时能够响应可屏蔽中断？
:::

<details class="answer">
<summary>展开解答</summary>

有有效INTR请求、IF=1、当前指令执行到可接受中断的边界，且不处在体系结构规定的暂时禁止窗口内，例如修改SS相关指令后的保护窗口。若由8259A管理，还须该请求未被屏蔽且通过优先级判定。LOCK等操作不能被理解为允许在任意内部步骤拆开执行。

</details>
