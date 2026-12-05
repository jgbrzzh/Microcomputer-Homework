## 单片机 · 考前自测 {#mcu-drills}

|知识点|回看位置|
|---|---|
|能区分 CPU、微型机、单片机|[定义与模块清单](#mcu-basics)，`MCU0.PPT` 第 24–33 页、`MCU1.PPT` 第 2、10–13 页|
|能画最小系统，能说出 EA、RST、电源与时钟的作用|[作业一](#mcu-minimum)，`MCU1.PPT` 第 14–26 页|
|能区分代码、片内数据和片外数据，能标地址|[作业二](#mcu-memory)，`MCU1.PPT` 第 27–38 页|
|能说出 PC、SP、PSW 和工作寄存器组|[硬件组成](#mcu-basics) 与 [作业二](#mcu-memory)，`MCU1.PPT` 第 37–48 页|

### 1 · 看硬件写定义

::: {.question}
一片芯片包含 8 位 CPU、Flash、RAM、定时器及 I/O。用一句话解释为什么称它为单片机，并指出 Flash、RAM 各存什么。
:::

<details class="answer">
<summary>展开解答</summary>

CPU、存储器和 I/O 等计算机部件集成于一片芯片，故为单片机。Flash 存程序与常量，RAM 存运行时变量和堆栈。

</details>

### 2 · 换晶振再算复位

::: {.question}
经典 12T AT89C51 用 6 MHz 晶振。算一个机器周期的时间。RST 高有效，振荡器工作后最短应保持高电平多久？
:::

<details class="answer">
<summary>展开解答</summary>

一个机器周期为 12 ÷ 6 MHz＝2 μs。至少保持两个机器周期，即 4 μs。

</details>

### 3 · 比较两种 EA 接法

::: {.question}
AT89C51 分别在 EA＝1 与 EA＝0 时取 0FFFH 和 1000H 的指令，判断每次从哪里取。
:::

<details class="answer">
<summary>展开解答</summary>

EA＝1 时，0FFFH 在片内 Flash，1000H 在片外程序空间。EA＝0 时两处都在片外程序空间。

</details>

### 4 · 算一个位地址

::: {.question}
求片内 RAM 字节地址 25H 的第 3 位（bit3）的位地址。
:::

<details class="answer">
<summary>展开解答</summary>

25H 比位寻址区起点 20H 高 5 个字节。5×8＋3＝43，故位地址为 2BH。同一个数值 2BH 也可以是字节地址，采用哪种解释由指令决定。

</details>

### 5 · 看 SP 画栈

::: {.question}
SP＝2FH，先后压入 36H 和 5AH，再弹出一次。写出两次压栈使用的地址、弹出值和最终 SP。
:::

<details class="answer">
<summary>展开解答</summary>

第一次压栈写入 [30H]＝36H，第二次写入 [31H]＝5AH。弹出时先从 31H 读出 5AH，再将 SP 减 1，所以最终 SP＝30H。

</details>
