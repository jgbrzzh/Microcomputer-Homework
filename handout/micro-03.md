## 微机原理第 3 章 · 指令集 {#micro-3}

::: {.question #scope-micro-3}
**重点：认指令及其作用、看指令格式、判断寻址方式；数字与大小写字母的 ASCII。** 先做[源操作数寻址](#c3s01)、[MOV 与 LEA 的区别](#c3s02)，再自测三组起始码：`0`=30H，`A`=41H，`a`=61H，其余字符按顺序递增。

**录音补充（06:46–11:32）：** 有两个操作数时，源和目的要分别判断寻址方式。练到三档：一条指令写执行结果，约五条指令追踪 AX 等寄存器，约十条以内的短程序概括用途。区分 `MOV AL,0` 与 `MOV AL,'0'`：前者装入 00H，后者装入 30H。
:::

先判源操作数来自寄存器、立即数还是内存。操作数在内存时，先算偏移，再选默认段。堆栈、串操作和移位单独跟踪寄存器变化。

本章题目　[填空 1](#c3f01) · [填空 2](#c3f02) · [填空 3](#c3f03) · [填空 4](#c3f04) · [简答 1](#c3s01) · [简答 2](#c3s02) · [简答 5](#c3s05) · [编程 1](#c3p01) · [编程 3](#c3p03) · [编程 5](#c3p05) · [编程 6](#c3p06)

### 填空 1 · PUSH与BP默认段 {#c3f01}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 8 页</p>

::: {.question}
**题目**

设 8086/8088 CPU 各寄存器的内容为 AX＝0000H，BX＝0127H，SP＝FFC0H，BP＝FFBEH，SS＝18A2H。现执行以下 3 条指令。

~~~asm
PUSH BX
MOV AX,[BP]
PUSH AX
~~~

执行完第 1 条指令后，SP＝（　）。执行完第 3 条指令后，AX＝（　）、BX＝（　）、SP＝（　）。
:::

<details class="answer">
<summary>展开解答</summary>

初值AX=0000H、BX=0127H、SP=FFC0H、BP=FFBEH。①PUSH BX先使SP减2，所以SP=FFBEH，并把0127H写到SS:FFBE。②MOV AX,[BP]默认使用SS段，BP恰好指向刚压入的字，因此AX=0127H。③PUSH AX再使SP减2，故最终AX=0127H、BX=0127H、SP=FFBCH。PUSH不改变源寄存器BX。

</details>

### 填空 2 · 中断返回 {#c3f02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 8 页</p>

::: {.question}
**题目**

从中断服务子程序返回时应使用（　）指令。
:::

<details class="answer">
<summary>展开解答</summary>

IRET。它依次恢复IP、CS、FLAGS；普通近RET只恢复IP，不能用于代替标准中断返回。

</details>

### 填空 3 · LEA读取什么 {#c3f03}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 8 页</p>

::: {.question}
**题目**

数据段中 28A0H 单元的符号地址为 VAR，单元内容为 8C00H。执行 LEA AX,VAR 后，AX 的内容为（　）。
:::

<details class="answer">
<summary>展开解答</summary>

AX=28A0H。VAR的偏移是28A0H，内存内容8C00H不参与LEA计算。若写MOV AX,VAR才读取该字内容。

</details>

### 填空 4 · 循环移位 {#c3f04}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 8 页</p>

::: {.question}
**题目**

下列程序执行后，BX 的内容为（　）。

~~~asm
MOV CL,3
MOV BX,087H
ROL BX,1
ROR BX,CL
~~~
:::

<details class="answer">
<summary>展开解答</summary>

初值 BX=`0087H`。`ROL BX,1` 得 `010EH`；`ROR BX,CL`（CL=3）分三步得到 `0087H → 8043H → C021H`。所以 **BX=`C021H`**。按 16 位 BX 循环移位，不是按 8 位 BL。

**快速核对。** 在同一个 16 位环上先左转 1 位再右转 3 位，等效于右转 2 位。原数低二位 `11` 移入最高两位。

</details>

### 简答 1 · 源操作数寻址与物理地址 {#c3s01}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 8 页</p>

::: {.question}
**题目**

设 DS＝6000H、ES＝2000H、SS＝1500H、SI＝00A0H、BX＝0800H、BP＝1200H。分别指出下列指令**源操作数**的寻址方式，并计算除立即寻址外源操作数的物理地址。寄存器本身没有内存物理地址。

~~~asm
MOV AX,BX
MOV AX,4[BX][SI]
MOV AL,'B'
MOV DI,ES:[BX]
MOV DX,[BP]
~~~
:::

<details class="answer">
<summary>展开解答</summary>

已知DS=6000H、ES=2000H、SS=1500H、SI=00A0H、BX=0800H、BP=1200H。

①MOV AX,BX：寄存器寻址，源为BX，没有源操作数的内存物理地址。

②MOV AX,4[BX][SI]：基址变址加位移寻址；EA=0800H+00A0H+4=08A4H，默认DS，PA=60000H+08A4H=608A4H；字的第二字节在608A5H。

③MOV AL,'B'：立即寻址，立即数为42H；它随指令编码给出，无独立的数据区地址。

④MOV DI,ES:[BX]：寄存器间接寻址且有ES段超越，PA=20000H+0800H=20800H。

⑤MOV DX,[BP]：基址寄存器间接寻址，含BP时默认SS，PA=15000H+1200H=16200H。不能写成DS:BP。

</details>

### 简答 2 · MOV与LEA的区别 {#c3s02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 8 页</p>

::: {.question}
**题目**

说明 MOV BX,5[BX] 与 LEA BX,5[BX] 的区别。
:::

<details class="answer">
<summary>展开解答</summary>

MOV BX,5[BX]先计算旧BX+5作为EA，从DS:EA读取一个字到BX；LEA BX,5[BX]只计算EA并把它送BX，不访问该地址的数据。例如旧BX=1000H，DS:1005H的字为ABCDH，则两条指令独立执行后的BX分别为ABCDH和1005H。

</details>

### 简答 5 · STD与REP STOSW程序功能 {#c3s05}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 8–9 页</p>

::: {.question}
**题目**

说明下列程序段的功能。

~~~asm
STD
LEA DI,[1200H]
MOV CX,0F00H
XOR AX,AX
REP STOSW
~~~
:::

<details class="answer">
<summary>展开解答</summary>

STD置DF=1；DI=1200H，CX=0F00H=3840，AX=0。REP STOSW把零字写到ES:DI，每次DI减2，共写3840字=7680字节，最终CX=0、DI=F400H（16位回绕）。

准确写入范围是ES:0000H～1201H以及ES:F402H～FFFFH，分成两段；不是从1200H向高地址清零。第一字写1200H、1201H，之后写11FEH、11FFH，依次向下，越过0000H后回绕。该程序需ES有效，且结束后DF仍为1；后续正常正向串操作前应CLD。

</details>

### 编程 1 · 清零 换半字节 清位与测位 {#c3p01}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 9 页</p>

::: {.question}
**题目**

按下列要求写出相应的指令或程序段。

1. 写出两条使 AX 寄存器内容为 0 的指令。
2. 使 BL 寄存器中的高 4 位和低 4 位互换。
3. 屏蔽 CX 寄存器的位 11、位 7 和位 3。
4. 测试 DX 中的位 0 和位 8 是否为 1。
:::

<details class="answer">
<summary>展开解答</summary>

（1）两种独立清AX方法：MOV AX,0；XOR AX,AX。前者不影响标志，后者会改变算术状态标志。

（2）交换BL高低4位：8086用CL给出多位移位次数。

```asm
MOV CL,4
ROL BL,CL
```

（3）屏蔽CX的bit11、bit7、bit3，即清零这些位。掩码=FFFFH−0888H=F777H。

```asm
AND CX,0F777H
```

（4）若要求bit0与bit8同时为1，不能只用TEST DX,0101H后判断非零，那只能说明至少一位为1。

```asm
MOV AX,DX
AND AX,0101H
CMP AX,0101H
JE BOTH_ONE
; 不满足时继续其他处理
```

</details>

### 编程 3 · 统计200字节中的零 {#c3p03}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 9 页</p>

::: {.question}
**题目**

编写程序，统计以 BUFFER 为首地址的连续 200 个单元中 0 的个数。
:::

<details class="answer">
<summary>展开解答</summary>

```asm
LEA SI,BUFFER
MOV CX,200
XOR BX,BX          ; BX记录零的个数
ZLOOP: CMP BYTE PTR [SI],0
JNE ZNEXT
INC BX
ZNEXT: INC SI
LOOP ZLOOP
```

逐字节判断，遇零则计数，循环200次。结果BX范围0～200；不修改原数据。SI结束时指向BUFFER+200。

</details>

### 编程 5 · 三个无符号字节的和与积 {#c3p05}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 9 页</p>

::: {.question}
**题目**

设内存数据段中以 M1 为首地址的字节单元中存放了 3 个无符号字节数。编程求 3 个数之和及 3 个数的乘积，并将结果分别存放在 M2 和 M3 单元中。
:::

<details class="answer">
<summary>展开解答</summary>

最大和为3×255=765，需要16位M2；最大积255³=16,581,375，需要24位M3。预留M2 DW ?、M3 DB 3 DUP(?)。

```asm
XOR AX,AX
MOV AL,BYTE PTR M1
ADD AL,BYTE PTR M1+1
ADC AH,0
ADD AL,BYTE PTR M1+2
ADC AH,0
MOV WORD PTR M2,AX

MOV AL,BYTE PTR M1
MUL BYTE PTR M1+1        ; 第一、二个数的积在AX
XOR BX,BX
MOV BL,BYTE PTR M1+2
MUL BX                   ; 16×16，DX:AX，实际最多24位
MOV WORD PTR M3,AX
MOV BYTE PTR M3+2,DL
```

第二次MUL须用字操作数BX；若继续MUL字节，只会把AL作为被乘数，第一次乘积的AH就被漏掉。

</details>

### 编程 6 · 按递减地址传送17字节 {#c3p06}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 9 页</p>

::: {.question}
**题目**

编写程序，利用串操作指令，实现按减地址方向将数据段 1000H～1010H 传送到附加段从 2000H 开始的区域中。
:::

<details class="answer">
<summary>展开解答</summary>

原范围1000H～1010H两端均含，共11H=17字节。目的区域从2000H开始，占2000H～2010H。为保持对应位置的数据顺序又按递减地址搬运，应从两个区域的末端开始：DS:1010H送到ES:2010H，最终DS:1000H送到ES:2000H。

```asm
MOV SI,1010H
MOV DI,2010H
MOV CX,11H
STD
REP MOVSB
CLD
```

这里“从2000H开始的区域”指目的区基址2000H。若另行规定第一份读出的数据必须直接写到2000H，才应把DI改为2000H，此时目的区变成1FF0H～2000H，含义不同。答题应区分区域起始地址与递减搬运时的首个写入地址。

</details>

### 第 3 章 · 录音重点补题 {#recording-drills-3}

按本次课堂复习要求自测。点击「展开解答」核对；旧作业题号不变。

#### 补题 1 · 一条指令：两个操作数分别判寻址 {#recording-drills-3-1}

::: {.question}
**题目**

设 DS=`1000H`、BX=`0010H`、SI=`0004H`。执行 `MOV AL,[BX+SI+2]`。写出源与目的寻址方式、源物理地址；若该内存字节为 `5AH`，AL 变成什么？
:::

<details class="answer">
<summary>展开解答</summary>

源是带位移的基址变址寻址，默认段 DS；目的为寄存器寻址。有效地址 `0016H`，物理地址 `10016H`；执行后 AL=`5AH`。

</details>

#### 补题 2 · 五条指令：追踪 AX {#recording-drills-3-2}

::: {.question}
**题目**

依次执行以下五条，逐条写出 AX 的值，特别留意最后一次交换的是哪两个寄存器。

```asm
MOV AX, 1205H
MOV BL, 03H
ADD AL, BL
SHL AL, 1
XCHG AH, AL
```
:::

<details class="answer">
<summary>展开解答</summary>

AX 依次为 `1205H → 1205H → 1208H → 1210H → 1012H`。第二条只写 BL；最后 AH 与 AL 交换，不影响 BL。

</details>

#### 补题 3 · 十条以内：读懂一段短程序 {#recording-drills-3-3}

::: {.question}
**题目**

假定 DS:SI 指向 4 个字节 `41H、30H、39H、61H`。程序的用途是什么？执行完 AL 为多少？

```asm
MOV CX, 4
XOR AL, AL
again:
CMP BYTE PTR [SI], '0'
JB next
CMP BYTE PTR [SI], '9'
JA next
INC AL
next:
INC SI
LOOP again
```
:::

<details class="answer">
<summary>展开解答</summary>

`JB`、`JA` 做无符号比较；只有 `30H–39H` 会执行 `INC AL`。程序统计这 4 个字节里的 ASCII 数字字符，AL=`02H`。

</details>
