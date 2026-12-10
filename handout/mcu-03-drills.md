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

### 51 单片机 · 录音重点补题 {#recording-drills-51}

按本次课堂复习要求自测。点击「展开解答」核对；旧作业题号不变。

#### 补题 1 · 最小系统：排查接错的 EA {#recording-drills-51-1}

::: {.question}
**题目**

AT89C51 程序烧在片内。有电、有晶振，RST 上电先高后低，但 EA 接地。复位后第一条指令从哪里取？怎样改？复述最小系统四块。
:::

<details class="answer">
<summary>展开解答</summary>

复位 PC 为 `0000H`；EA 低时从片外程序存储器取指。要执行片内程序，把 EA 置高。最小系统要检查电源和地、时钟、有效的复位脉冲、EA 的正确接法。录音没确认是否必须画图，练这题是为了理解连线。

</details>

#### 补题 2 · 四种需求选四个片内模块 {#recording-drills-51-2}

::: {.question}
**题目**

读一排并行开关、向电脑发串行数据、外部事件来了才响应、统计外部脉冲，分别优先用 51 的哪类片内模块？不写程序。
:::

<details class="answer">
<summary>展开解答</summary>

依次是 **并行 I/O、串口、外部中断、定时器／计数器的外部计数模式**。同一个定时器／计数器如果按内部时基累加，用途就是定时。

</details>

#### 补题 3 · 单片机和微机：比较集成方式 {#recording-drills-51-3}

::: {.question}
**题目**

用一句话区分典型 8088 实验箱与 AT89C51 单片机方案；再给一个只讲模块分工、不写程序的小应用。
:::

<details class="answer">
<summary>展开解答</summary>

典型 8088 系统需外接存储器和多种接口芯片，AT89C51 在一片上集成 CPU、程序／数据存储和若干接口。例：按键触发外部中断，CPU 通过并口改变指示灯，定时器决定亮多久。应用只用于理解模块，不当作额外考试要求。

</details>
