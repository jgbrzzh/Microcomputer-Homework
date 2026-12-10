## 微机原理第 4 章 · 汇编语言程序设计 {#micro-4}

::: {.question #scope-micro-4}
**重点：`DB`、`DW` 数据定义与 `EQU` 常量。** 依次做 [EQU](#c4f03)、[偏移与取值](#c4f04)、[逐字节布局](#c4s06)。先判断是否分配空间，再写分配字节数和字节顺序。4.3.3 返回 DOS 与 4.4 交界处的标记不清楚，不据此排除整个汇编章节。

**录音补充（12:07–14:58）：** 按作业难度练数据段：给几项 `DB`、`DW`，夹一条 `EQU`，逐项写变量首地址和占用字节；`EQU` 不占空间，不推进后面变量的地址。短程序以读懂执行结果和用途为主。DOS／BIOS 调用在复核版里仍不能确认是否排除，时间紧先做本节明确点名的题。
:::

画内存表时先数每项分配的字节，字和双字按小端顺序逐字节写。遇到 EQU、ORG 或 OFFSET，先区分常数、位置计数与内容。

本章题目　[填空 1](#c4f01) · [填空 2](#c4f02) · [填空 3](#c4f03) · [填空 4](#c4f04) · [简答 2](#c4s02) · [简答 5](#c4s05) · [简答 6](#c4s06) · [简答 7](#c4s07) · [编程 2](#c4p02) · [编程 3](#c4p03)

### 填空 1 · 汇编与链接 {#c4f01}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 10 页</p>

::: {.question}
**题目**

将汇编语言源程序转换为机器代码的过程称为（　）。要使它能够在计算机上运行，还需要通过（　）生成可执行文件。
:::

<details class="answer">
<summary>展开解答</summary>

源程序变为目标机器代码的过程为“汇编”；目标文件与所需模块生成可执行文件的过程为“链接”。运行时还需装入程序将可执行文件装入内存。

</details>

### 填空 2 · 非对齐字读取 {#c4f02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 10 页</p>

::: {.question}
**题目**

执行下列指令后，AX 寄存器中的内容是（　）。

~~~asm
TABLE DW 10,20,30,40,50
ENTRY DW 3
; …
MOV BX,OFFSET TABLE
ADD BX,ENTRY
MOV AX,[BX]
~~~
:::

<details class="answer">
<summary>展开解答</summary>

TABLE DW 10,20,30,40,50的字节依次是0A 00 14 00 1E 00 28 00 32 00。ENTRY DW 3，因此ADD BX,ENTRY使BX指向TABLE+3。该位置低字节00H、下一字节1EH，故AX=1E00H。不是第3个元素30；元素索引必须乘2后才是字节偏移。

</details>

### 填空 3 · EQU常量表达式 {#c4f03}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 10 页</p>

::: {.question}
**题目**

已知 ALPHA EQU 100、BETA EQU 25，表达式 ALPHA×100＋BETA 的值为（　）。
:::

<details class="answer">
<summary>展开解答</summary>

ALPHA EQU 100，BETA EQU 25，故ALPHA×100+BETA=10025D=2729H。默认十进制，不能把100误作100H。

</details>

### 填空 4 · ARY与偏移 {#c4f04}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 10 页</p>

::: {.question}
**题目**

执行下列两条指令后，AX＝（　）H，BX＝（　）H。

~~~asm
DSEG SEGMENT
    ORG 100H
ARY DW 3,4,5,6
CNT EQU 33
    DB 1,2,CNT+5,3
DSEG ENDS
; …
MOV AX,ARY+2
MOV BX,ARY+10
~~~
:::

<details class="answer">
<summary>展开解答</summary>

ORG 100H使ARY偏移100H；DW 3,4,5,6占8字节，接着DB 1,2,38,3，其中CNT+5=33+5=38D=26H。MOV AX,ARY+2读取第2个字，AX=0004H；MOV BX,ARY+10读取ARY+10与+11两个字节26H、03H，故BX=0326H。EQU不占存储单元。

</details>

### 简答 2 · 数据偏移与取值 {#c4s02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 10–11 页</p>

::: {.question}
**题目**

假设程序的数据段定义如下，写出每组指令执行后的结果。

~~~asm
DSEG SEGMENT
DATA1 DB 10H,20H,30H
DATA2 DW 10 DUP(?)
STRING DB '123'
DSEG ENDS
~~~

1. MOV AL,DATA1
2. MOV BX,OFFSET DATA2
3. LEA SI,STRING，随后执行 ADD DI,SI。
:::

<details class="answer">
<summary>展开解答</summary>

从数据段偏移0开始，DATA1 DB 10H,20H,30H占3字节；DATA2 DW 10 DUP(?)占20字节，因此DATA2偏移0003H；STRING DB '123'的偏移为0017H。

（1）MOV AL,DATA1后AL=10H。（2）MOV BX,OFFSET DATA2后BX=0003H。（3）LEA SI,STRING后SI=0017H，ADD DI,SI后DI=(原DI+0017H)模10000H。题目没有给原DI，不能编造最终DI常数。

</details>

### 简答 5 · DUP展开与内存分配 {#c4s05}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 11 页</p>

::: {.question}
**题目**

画图说明 DATA1、DATA2 分配的内存空间及初始化值。

~~~asm
DATA1 DB 'BYTE',12,12H,2 DUP(0,?,3)
DATA2 DW 4 DUP(0,1,2),?,-5,256H
~~~
:::

<details class="answer">
<summary>展开解答</summary>

DATA1 DB 'BYTE',12,12H,2 DUP(0,?,3)共4+1+1+2×3=12字节。相对偏移00～0B依次为：42 59 54 45 0C 12 00 ?? 03 00 ?? 03。??表示未初始化，不代表值必为00。

DATA2 DW 4 DUP(0,1,2),?,-5,256H共12+1+1+1=15个字=30字节。若紧跟DATA1，其起始相对偏移0CH。按字展开为：0000、0001、0002重复4次，再接????、FFFB、0256。对应字节为“00 00 01 00 02 00”重复4次，再接“?? ?? FB FF 56 02”。总空间42字节；负数字−5按16位补码FFFBH存储。

</details>

### 简答 6 · 数据段逐字节布局 {#c4s06}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 11 页</p>

::: {.question}
**题目**

图示下列数据段在内存中的存放形式。

~~~asm
DATA SEGMENT
DATA1 DB 10H,34H,07H,09H
DATA2 DW 2 DUP(42H)
DATA3 DB 'HELLO!'
DATA4 EQU 12
DATA5 DD 0ABCDH
DATA ENDS
~~~
:::

<details class="answer">
<summary>展开解答</summary>

从偏移0000H起：DATA1在0000～0003，字节10 34 07 09；DATA2在0004～0007，字节42 00 42 00；DATA3在0008～000D，'HELLO!'字节48 45 4C 4C 4F 21；DATA4 EQU 12不占空间；DATA5从000E开始，DD 0ABCDH按0000ABCDH存储，字节CD AB 00 00。合计18字节，最后一个偏移0011H。

</details>

### 简答 7 · 显示字符串程序 {#c4s07}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 11–12 页</p>

::: {.question}
**题目**

阅读下面的程序段，说明它实现的功能。

~~~asm
DATA SEGMENT
DATA1 DB 'ABCDEFG'
DATA ENDS
CODE SEGMENT
    ASSUME CS:CODE,DS:DATA
AAAA: MOV AX,DATA
    MOV DS,AX
    MOV BX,OFFSET DATA1
    MOV CX,7
NEXT: MOV AH,2
    MOV AL,[BX]
    XCHG AL,DL
    INC BX
    INT 21H
    LOOP NEXT
    MOV AH,4CH
    INT 21H
CODE ENDS
END AAAA
~~~
:::

<details class="answer">
<summary>展开解答</summary>

先建立DS，使BX指向'ABCDEFG'，CX=7。每轮把[BX]送AL，再用XCHG AL,DL把字符送到DL；AH=02H，INT 21H调用DOS单字符输出，BX递增，LOOP控制七次。因此屏幕依次显示ABCDEFG，最后AH=4CH退出DOS。XCHG也会把原DL送入AL，但该值下一轮会被覆盖，不影响本题输出。

</details>

### 编程 2 · 测试AL的bit1 {#c4p02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 12 页</p>

::: {.question}
**题目**

编写程序，测试 AL 寄存器的第 1 位（bit1）是否为 0。
:::

<details class="answer">
<summary>展开解答</summary>

```asm
TEST AL,02H
JZ BIT1_ZERO
; bit1为1的处理放这里
```

TEST只影响标志而不改AL。ZF=1表示掩码选中的位全为0，本题仅选bit1，故它为0。不要用CMP AL,02H替代测位，那会比较整个字节。

</details>

### 编程 3 · 8位二进制转8个ASCII字符 {#c4p03}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 12 页</p>

::: {.question}
**题目**

编写程序，将 BUFFER 中的一个 8 位二进制数转换为 ASCII 码，并按位数高低顺序存放在从 ANSWER 开始的内存单元中。
:::

<details class="answer">
<summary>展开解答</summary>

把BUFFER的一字节按bit7到bit0转成'0'/'1'，例如A6H变成字符串10100110，不是转换成十进制字符166。

```asm
MOV BL,BYTE PTR BUFFER
LEA DI,ANSWER
MOV CX,8
BINLOOP:
    SHL BL,1             ; 原最高位进入CF
    MOV AL,'0'
    ADC AL,0             ; CF=1时变为'1'
    MOV [DI],AL
    INC DI
    LOOP BINLOOP
```

ANSWER至少预留8字节。SHL和ADC之间不能插入会改变CF的指令；MOV不改变CF。

</details>

### 第 4 章 · 录音重点补题 {#recording-drills-4}

按本次课堂复习要求自测。点击「展开解答」核对；旧作业题号不变。

#### 补题 1 · DB／DW／EQU：手排数据段 {#recording-drills-4-1}

::: {.question}
**题目**

假定数据从偏移 `0000H` 开始：

```asm
X DB 12H, 34H
K EQU 5
Y DW 5678H
Z DB K
```

写出 X、Y、Z 的首偏移和内存逐字节布局；K 占不占空间？
:::

<details class="answer">
<summary>展开解答</summary>

X=`0000H`，Y=`0002H`，Z=`0004H`；逐字节为 `12H 34H 78H 56H 05H`。`DW` 小端序；`EQU` 只定义汇编期常量，`Z DB K` 才实际占一字节。

</details>

#### 补题 2 · ASCII：字符常量和数字常量 {#recording-drills-4-2}

::: {.question}
**题目**

补全 `'0'`、`'A'`、`'a'` 的 ASCII 值，再推导 `'7'`、`'D'`、`'f'`。`MOV AL,7` 和 `MOV AL,'7'` 分别装入什么？
:::

<details class="answer">
<summary>展开解答</summary>

三个起点是 `30H、41H、61H`。依次增加 7、3、5 得 `37H、44H、66H`。数字 7 装入 `07H`；字符 '7' 装入 `37H`。

</details>

#### 补题 3 · 把数据布局和程序结果串起来 {#recording-drills-4-3}

::: {.question}
**题目**

假定 DS 已指向数据段，起始偏移 0。执行后 AX、BL 是多少？

```asm
A1 DB 34H
N EQU 9
A2 DW 1278H

; 以下两条位于代码段
MOV AX, WORD PTR [A1]
MOV BL, N
```
:::

<details class="answer">
<summary>展开解答</summary>

内存依次为 `34H 78H 12H`。从 A1 起读一字，低字节是 `34H`、高字节是 `78H`，AX=`7834H`；BL=`09H`。`EQU` 不会在 A1 和 A2 之间插入字节。

</details>
