## 微机原理第 7 章 · 串行与并行数字接口 {#micro-7}

::: {.question #scope-micro-7}
**重点：串行与并行的概念；8253 六种方式（尤其方式 2、3）及初始化；8255 初始化与控制字。** 先做[串并比较](#c7s05)、[8253 六种方式](#c7s03)，再做 [8253 初始化](#c7d01)和 [8255 控制字与位操作](#c7d03)。用[设计 5](#c7d05)串联地址译码、两片初始化和接口读写。单片机页的“编程不考”不用于排除这里的初始化题。

**录音补充（19:29–23:26）：** 8255 要会写方式控制字，还要会按端口地址用 `IN` 读、用 `OUT` 写。8253 三个计数器独立，六种方式都要认；优先比较方式 2（频率发生器，每周期有一个输入时钟宽的低脉冲）和方式 3（方波发生器，奇数初值时高、低电平各占的时钟数差 1）。动笔顺序：定通道／方式 → 按输出周期算初值 → 写控制字 → 按所选读写格式写初值。练到能写短初始化程序段即可。
:::

对 8253 先定波形和模式，再用输入频率算计数初值。对 8255 先写端口方向，再组方式字或 BSR 控制字。

本章题目　[填空 1](#c7f01) · [填空 2](#c7f02) · [填空 5](#c7f05) · [填空 6](#c7f06) · [简答 3](#c7s03) · [简答 4](#c7s04) · [简答 5](#c7s05) · [设计 1](#c7d01) · [设计 3](#c7d03) · [设计 5](#c7d05)

### 填空 1 · 串行通信传送方式 {#c7f01}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 1 页</p>

::: {.question}
**题目**

在串行通信中，有 3 种数据传送方式，分别是单工方式、（　）方式和（　）方式。
:::

<details class="answer">
<summary>展开解答</summary>

单工、半双工、全双工。单工只允许一个方向；半双工允许两个方向但不能同时；全双工允许双方同时收发。与同步/异步这一时钟组织分类不同。

</details>

### 填空 2 · 收发双方须一致的参数 {#c7f02}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 1 页</p>

::: {.question}
**题目**

根据串行通信规程规定，收发双方的（　）必须保持相同，才能保证数据的正确传送。
:::

<details class="answer">
<summary>展开解答</summary>

通常填“波特率”。异步串行通信还需数据位数、奇偶校验和停止位等帧格式一致，才能正确解释一帧。不能以“双方都有串口”代替通信参数匹配。

</details>

### 填空 5 · 8253启动条件 {#c7f05}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 2 页</p>

::: {.question}
**题目**

8253 可编程定时/计数器有两种启动方式。在软件启动时，要使计数正常进行，GATE 端必须为（　）电平。在硬件启动时该端必须为（　）电平。
:::

<details class="answer">
<summary>展开解答</summary>

软件启动的相关方式正常计数时GATE应保持高电平；硬件触发启动依赖GATE的上升沿，即低到高变化。第二空严格说应填“上升沿（正跳变）”，不是只填高电平。GATE作用随方式不同而变化。

</details>

### 填空 6 · 8255方式2端口 {#c7f06}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 2 页</p>

::: {.question}
**题目**

在 8255 并行接口中，能够工作在方式 2 的端口是（　）端口。
:::

<details class="answer">
<summary>展开解答</summary>

A端口。B只能工作于方式0或1；C既可作通用I/O，也可提供A、B的握手与状态线。

</details>

### 简答 3 · 8253六种工作方式 {#c7s03}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 2 页</p>

::: {.question}
**题目**

说明 8253 的 6 种工作方式。时钟信号 CLK 和门控信号 GATE 分别起什么作用？
:::

<details class="answer">
<summary>展开解答</summary>

方式0：计数结束中断，写初值后OUT先低，到终值变高，适合软件定时。方式1：硬件可重触发单稳，GATE上升沿触发，OUT低电平持续约N个时钟周期。方式2：速率发生器，周期N个CLK，每周期产生宽1个CLK的负脉冲。方式3：方波发生器，周期N个CLK，N为偶数时高低各N/2，奇数时高(N+1)/2、低(N−1)/2。方式4：软件触发选通信号，计数结束输出一个CLK宽负脉冲。方式5：硬件触发选通信号，由GATE上升沿触发，终值输出一个CLK宽负脉冲。

CLK提供计数时基，经典8253在规定的时钟边沿推进计数；GATE用于允许、禁止或触发/重触发，具体依所选方式决定。方式2/3的GATE低会禁止计数并使OUT高，恢复上升沿后重新开始。8253只有16位计数器，二进制计数写0000H代表65536，不能表示任意更大的N。

![8253初值计算图](assets/timer.png)

</details>

### 简答 4 · 8255端口工作方式 {#c7s04}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 2 页</p>

::: {.question}
**题目**

8255 各端口可工作在几种方式下？当 A 口工作在方式 2 下时，端口 B 和 C 工作于什么方式下？
:::

<details class="answer">
<summary>展开解答</summary>

A端口可选方式0基本输入输出、方式1选通输入输出、方式2双向总线；B端口可选方式0或1；C端口在方式0可按高/低4位设置方向，在其他方式中部分引脚被分配为握手和中断信号。A为方式2时，PC3～PC7服务A组握手，B仍可独立选择方式0或1；PC0～PC2能否当通用I/O取决于B组是否占用它们。不能说“A为方式2，B也必须为方式2”。

</details>

### 简答 5 · 串行与并行比较 {#c7s05}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 2 页</p>

::: {.question}
**题目**

试比较并行通信与串行通信的特点。
:::

<details class="answer">
<summary>展开解答</summary>

并行一次传多位，需要更多信号线，近距离简单且可获得较高总吞吐，但布线、串扰和时序偏斜限制距离。串行按时间顺序传位，引脚少、线缆简单，更适合较远距离；现代高速串行也能达到很高吞吐。不能一概写“并行一定比串行快”。

</details>

### 设计 1 · 2MHz时钟产生10微秒方波 1毫秒脉冲 1秒脉冲 {#c7d01}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 2 页</p>

::: {.question}
**题目**

8253 的接口地址为 D0D0H～D0D3H，时钟频率为 2MHz。分别用计数器 0、1、2 产生周期为 10μs 的对称方波，并且每隔 1ms 和 1s 产生一个负脉冲。画出与 8088 系统的连接图，并编写初始化程序。
:::

<details class="answer">
<summary>展开解答</summary>

端口：计数器0=D0D0H，1=D0D1H，2=D0D2H，控制口=D0D3H。直接2MHz计1秒需要2,000,000，大于65536，单个计数器装不下。因此采用级联：CLK0接2MHz，OUT0接CLK1，OUT1接CLK2，GATE0～2保持高。

计数器0取方式3、N0=2MHz×10μs=20=0014H，输出100kHz对称方波。计数器1取方式2，CLK1=100kHz，N1=100=0064H，输出每1ms一个负脉冲，脉宽1个CLK1周期=10μs。计数器2取方式2，CLK2为每1ms一次下降沿，N2=1000=03E8H，稳态下每1s一个负脉冲，低电平宽1个CLK2周期约1ms。

接口连接：D0～D7接数据总线，A0、A1接锁存后的系统A0、A1，/RD=/IOR、/WR=/IOW，/CS匹配端口D0D0H～D0D3H，即A15～A2固定。先装下游计数器，再装上游计数器。

```text
2MHz → CLK0 [方式3 N=20] OUT0 → CLK1 [方式2 N=100]
                                              OUT1 → CLK2 [方式2 N=1000] → OUT2
OUT0：10μs周期方波     OUT1：1ms周期负脉冲     OUT2：1s周期负脉冲
```

```asm
; 计数器2：选择10、先低后高11、方式010、二进制0 → B4H
MOV DX,0D0D3H
MOV AL,0B4H
OUT DX,AL
MOV DX,0D0D2H
MOV AL,0E8H
OUT DX,AL
MOV AL,03H
OUT DX,AL
; 计数器1：01 11 010 0 → 74H
MOV DX,0D0D3H
MOV AL,74H
OUT DX,AL
MOV DX,0D0D1H
MOV AL,64H
OUT DX,AL
MOV AL,00H
OUT DX,AL
; 计数器0：00 11 011 0 → 36H
MOV DX,0D0D3H
MOV AL,36H
OUT DX,AL
MOV DX,0D0D0H
MOV AL,14H
OUT DX,AL
MOV AL,00H
OUT DX,AL
```

上述周期描述为初始化完成后的稳定周期，不承诺三级输出首个脉冲从同一个零时刻严格同步。若要求同步起始，应增加受控GATE及外部启动逻辑。不能给每级都接2MHz却仍把N2写成03E8H，那只得到0.5ms。

![2MHz时钟产生10微秒方波 1毫秒脉冲 1秒脉冲接线参考图](assets/c7d01-solution.png)

**反向复核。** 先从末级要求倒推：1 Hz 由前一级的 1 kHz 除以 1000 得到，1 kHz 由首级的 100 kHz 除以 100 得到，100 kHz 由 2 MHz 除以 20 得到。三组初值仍是 20、100、1000。

</details>

### 设计 3 · A380H至A383H的8255及PC按位置位 {#c7d03}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 2 页</p>

::: {.question}
**题目**

8255 接口地址为 A380H～A383H，工作于方式 0，A、B 口均为输出。要求 PC₄ 清零、PC₇ 置 1。画出 8255 与 8088 系统的连接图，并编写初始化程序。
:::

<details class="answer">
<summary>展开解答</summary>

PA=A380H、PB=A381H、PC=A382H、控制=A383H。A、B都为方式0输出，C也取输出时，方式控制字80H。PC4清零的BSR控制字=0×80H+(4×2)+0=08H；PC7置1=7×2+1=0FH。BSR的D7=0，D3～D1选择位号，D0选择置1或清0，不会重设其他端口方式。

```asm
MOV DX,0A383H
MOV AL,80H
OUT DX,AL
MOV AL,08H
OUT DX,AL             ; PC4=0
MOV AL,0FH
OUT DX,AL             ; PC7=1
```

8255 D0～D7 接系统数据总线，A0、A1 接锁存后的系统 A0、A1，/RD、/WR 接 /IOR、/IOW，RESET 接系统复位。仅在 I/O 周期且 A15～A2 匹配 A380H 的高 14 位时拉低 /CS。这里设C为输出是让题目要求的PC4/PC7能实际驱动外部引脚；若设为输入，仅改输出锁存器不能得到所需引脚输出。

![A380H至A383H的8255及PC按位置位接线参考图](assets/c7d03-solution.png)

</details>

### 设计 5 · 图7-51端口 100Hz方波及I/O子程序 {#c7d05}

<p class="source">指定作业 · 第七章习题.pdf · PDF 第 2–3 页</p>

::: {.question}
**题目**

某 8088 系统的 I/O 接口电路如图 7-51 所示。

1. 根据图中的接线，写出 8255、8253 各端口的地址。书上本小问写作图 7-49，随题电路的图注为图 7-51。
2. 编写 8255 与 8253 的初始化程序。其中 8253 的 OUT₁ 输出 100Hz 方波，8255 的 A 口输出，B 口与 C 口输入。
3. 为 8255 编写一个 I/O 控制子程序。每调用一次，先检查 PC₀：为 0 就循环等待，为 1 就从 B 口读取波段开关 K 的当前位置（0～7），从 A 口的 PA₀～PA₂ 输出该位置的二进制码，供 LED 显示。

![随题图 7-51，8088 接 8253、8255 和波段开关](assets/fig-7-51.png)
:::

<details class="answer">
<summary>展开解答</summary>

（1）在 8088 的 I/O 周期，I/O/M＝1，与门输出等于 A15。8253 的 /CS 直接接与门输出，8255 的 /CS 接反相输出；两者都是低有效。因此 **A15＝0 选 8253（0000H～0003H），A15＝1 选 8255（8000H～8003H）**。A1、A0 决定片内端口，A14～A2 未译码，所以这些只是代表地址：例如 0004H～0007H、8004H～8007H 分别是两片的镜像地址。图中省略了读写线，完整接线应用 /IOR、/IOW 限定读写。

（2）CLK1=1MHz，目标100Hz，N=10000D=2710H。计数器1方式3、先低后高、二进制，控制字76H。8255的PA输出、PB与PC输入，方式0，控制字8BH。

```asm
MOV DX,0003H
MOV AL,76H
OUT DX,AL
MOV DX,0001H
MOV AL,10H
OUT DX,AL
MOV AL,27H
OUT DX,AL
MOV DX,8003H
MOV AL,8BH
OUT DX,AL
```

（3）波段开关K的一端接地，选中位读0，其余位通过上拉读1。反相后得到单热码，再求该1所在位号0～7，通过PA输出二进制编号，交给图中的字形译码器。下面子程序等待PC0=1再读取；若数据不是恰有一位为0则重读，防止过渡态误显示。

```asm
IO_CONTROL PROC NEAR
PUSH AX
PUSH BX
PUSH CX
PUSH DX
IO_WAIT:
    MOV DX,8002H
    IN AL,DX
    TEST AL,01H
    JZ IO_WAIT
    MOV DX,8001H
    IN AL,DX
    NOT AL
    OR AL,AL
    JZ IO_WAIT
    MOV BL,AL
    DEC BL
    TEST BL,AL            ; x & (x-1)=0代表仅一位为1
    JNZ IO_WAIT
    XOR CL,CL
IO_FIND:
    SHR AL,1
    JC IO_FOUND
    INC CL
    JMP IO_FIND
IO_FOUND:
    MOV AL,CL
    MOV DX,8000H
    OUT DX,AL
POP DX
POP CX
POP BX
POP AX
RET
IO_CONTROL ENDP
```

此题按PC0高电平条件取样，不是保证每次只在100Hz上升沿取一次。若需要每周期单次采样，还应先等待PC0变低，再等待变高。

![图7-51端口 100Hz方波及I/O子程序接线参考图](assets/c7d05-solution.svg)

</details>

### 第 7 章 · 录音重点补题 {#recording-drills-7}

按本次课堂复习要求自测。点击「展开解答」核对；旧作业题号不变。

#### 补题 1 · 串行还是并行：用传输过程说明 {#recording-drills-7-1}

::: {.question}
**题目**

两台设备传一个 8 位字节。甲的数据线上按拍依次送 8 位；乙有 8 条数据线，同一时刻送 8 位。分别是哪种？若甲用异步串行，还须约定什么？
:::

<details class="answer">
<summary>展开解答</summary>

甲是串行，乙是并行。异步串行的收发双方至少须约定波特率和帧格式，如数据位、校验位、停止位。这里比较的是数据位怎样送，不把时钟线、地线等统算为数据线。

</details>

#### 补题 2 · 8253：六种方式辨认，再算方式 2／3 {#recording-drills-7-2}

::: {.question}
**题目**

把以下六项按方式号 0–5 排序：方波、软件触发选通、周期窄低脉冲、计满翻高、硬件触发选通、硬件可重触发单稳。若方式 2 和 3 均取 `N=5`、GATE 保持高，各画一周期高低电平。
:::

<details class="answer">
<summary>展开解答</summary>

方式 0–5 依次是：计满翻高、硬件可重触发单稳、周期窄低脉冲、方波、软件触发选通、硬件触发选通。稳态下方式 2 是高 4 个 CLK、低 1 个 CLK；方式 3 是高 3 个 CLK、低 2 个 CLK；两者周期都是 5 个 CLK。

</details>

#### 补题 3 · 8253 初始化：把频率、方式和字节顺序连起来 {#recording-drills-7-3}

::: {.question}
**题目**

8253 的通道 0 为 `300H`、控制口为 `303H`。输入 2 MHz，要求方式 2 输出 1 kHz，二进制，先低后高。写初始化程序段。
:::

<details class="answer">
<summary>展开解答</summary>

`N=2000=07D0H`，控制字为 `00 11 010 0B=34H`。端口大于 `FFH`，用 DX。

```asm
MOV DX, 303H
MOV AL, 34H
OUT DX, AL
MOV DX, 300H
MOV AL, 0D0H
OUT DX, AL
MOV AL, 07H
OUT DX, AL
```

</details>

#### 补题 4 · 8255 初始化：读按键、写指示灯 {#recording-drills-7-4}

::: {.question}
**题目**

8255 的 A、B、C、控制口分别为 `320H–323H`。B 口接独立按键，A 口接灯，C 上／下半均置输出。无握手，写初始化并把 B 的原始输入送 A。
:::

<details class="answer">
<summary>展开解答</summary>

方式 0，A 输出、B 输入、C 上／下输出，方式字 `10000010B=82H`。不另加有效电平反相，因为题目要求送原始输入。

```asm
MOV DX, 323H
MOV AL, 82H
OUT DX, AL
MOV DX, 321H
IN  AL, DX
MOV DX, 320H
OUT DX, AL
```

</details>
