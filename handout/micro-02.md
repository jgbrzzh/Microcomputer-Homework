## 微机原理第 2 章 · 微处理器技术 {#micro-2}

先分清地址线、段内偏移和物理地址。总线时序先写 T1～T4，再按 READY 判断等待。

本章题目　[填空 1](#c2f01) · [填空 2](#c2f02) · [填空 3](#c2f03) · [填空 4](#c2f04) · [填空 6](#c2f06) · [简答 2](#c2s02) · [简答 3](#c2s03) · [简答 4](#c2s04) · [简答 5](#c2s05)

### 填空 1 · 36位地址总线 {#c2f01}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 3 页</p>

::: {.question}
**题目**

某微处理器的地址总线宽度为 36 位，它能直接访问的物理地址空间为（　）B。
:::

<details class="answer">
<summary>展开解答</summary>

按字节寻址，空间=2³⁶B=68,719,476,736B=64GiB。不能只写36B，也不能把数据总线宽度再乘进去。

</details>

### 填空 2 · 8086逻辑段最大长度 {#c2f02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 3 页</p>

::: {.question}
**题目**

在 8086/8088 系统中，一个逻辑分段最大为（　）字节。
:::

<details class="answer">
<summary>展开解答</summary>

16位段内偏移从0000H到FFFFH，共2¹⁶=65536字节，即64KiB。段寄存器也是16位，并不意味着一个段只有16字节。

</details>

### 填空 3 · DS为8200H的数据段边界 {#c2f03}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 3 页</p>

::: {.question}
**题目**

在 80386 实地址模式下，若 DS＝8200H，则当前数据段的最小地址是（　）H，最大地址是（　）H。
:::

<details class="answer">
<summary>展开解答</summary>

段基址=8200H×10H=82000H。最小物理地址82000H，最大82000H+FFFFH=91FFFH。

</details>

### 填空 4 · 1FB0H:1200H 对应的物理地址 {#c2f04}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 3 页</p>

::: {.question}
**题目**

已知存储单元的逻辑地址为 1FB0H:1200H，其对应的物理地址是（　）H。
:::

<details class="answer">
<summary>展开解答</summary>

1FB0H×10H+1200H=1FB00H+1200H=20D00H。段地址左移4位，不是左移1位。

**口算复核。** 把段基址与偏移按十六进制对齐相加，`1FB00H + 01200H = 20D00H`。反求一个等价逻辑地址可写 `20D0H:0000H`，它们指向同一物理单元。

</details>

### 填空 6 · 基本总线周期 {#c2f06}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 3 页</p>

::: {.question}
**题目**

在 8086/8088 系统中，一个基本的总线周期包含（　）个时钟周期。
:::

<details class="answer">
<summary>展开解答</summary>

4个时钟周期，即T1、T2、T3、T4。慢速外设或存储器可使总线周期增加等待周期Tw。

</details>

### 简答 2 · EU与BIU {#c2s02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 3 页</p>

::: {.question}
**题目**

说明 8088 CPU 中 EU 和 BIU 的主要功能。在执行指令时，EU 能直接访问内存吗？
:::

<details class="answer">
<summary>展开解答</summary>

EU执行部件负责指令译码、算术逻辑运算和寄存器操作；BIU总线接口部件负责生成物理地址、取指、访问存储器/I/O及维护指令预取队列。EU需要内存操作数时向BIU提出请求，不能绕过BIU直接访问外部内存。8088预取队列4字节，8086为6字节。

</details>

### 简答 3 · 何时插入Tw {#c2s03}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 3 页</p>

::: {.question}
**题目**

在总线周期中，何时需要插入等待周期 T<sub>W</sub>？插入 T<sub>W</sub> 的个数取决于什么因素？
:::

<details class="answer">
<summary>展开解答</summary>

当CPU在规定采样时刻检测到READY无效，说明所访问的存储器或外设尚未准备好，便在T3之后、T4之前插入Tw，继续采样READY。Tw的个数取决于器件响应速度、总线接口延迟与CPU时钟周期的相对关系；不能简单认为每次访存固定插入一个Tw。

</details>

### 简答 4 · 物理地址对应的逻辑地址是否唯一 {#c2s04}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 3 页</p>

::: {.question}
**题目**

若已知物理地址，其逻辑地址唯一吗？
:::

<details class="answer">
<summary>展开解答</summary>

不唯一。物理地址=段×16+偏移，不同段/偏移组合可以相同。例如1234H:0010H与1235H:0000H都指向12350H。在8086的20位地址总线上，超过FFFFFH的进位还会被截断。

</details>

### 简答 5 · 最小模式系统的基本部件 {#c2s05}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 3 页</p>

::: {.question}
**题目**

8086/8088 CPU 在最小模式下的系统构成至少包含哪些基本部分（器件）？
:::

<details class="answer">
<summary>展开解答</summary>

CPU、时钟/复位电路（如8284）、地址锁存器、必要的数据总线收发缓冲器、存储器、地址译码与读写控制电路，按应用再接I/O接口。地址/数据复用引脚须由ALE配合锁存器分离地址；否则地址在数据阶段不能稳定保持。最小模式由CPU产生主要总线控制信号，不要求再用8288总线控制器。

</details>
