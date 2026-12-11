## 微机原理第 5 章 · 半导体存储器 {#micro-5}

::: {.question #scope-micro-5}
**重点：存储器构建与地址范围双向转换，地址线、数据线、片选的接法。** 先做[由译码电路反推地址范围](#c5f08)，再做[给定 ROM/RAM 地址设计接口](#c5d02)。画完分开检查片内地址、数据位宽、片选条件；8086 再查奇偶存储体。第 1 章逻辑电路处的叉不影响这部分。

**录音补充（15:28–16:34）：** 练两种出题方向：① 给总线接线图，写每片（或每组）芯片的地址范围；② 给地址范围和芯片规格，先算片数，再接地址线、数据线、读写控制线和片选线。做第二类题时，先分清扩字数还是扩位宽，再决定哪些地址位进片内、哪些位参与片选。
:::

先算每段容量与芯片组织，再把低地址分给片内、高地址分给片选。8086 还要加奇偶存储体选通。

本章题目　[填空 4](#c5f04) · [填空 7](#c5f07) · [填空 8](#c5f08) · [简答 3](#c5s03) · [设计 2](#c5d02) · [设计 5](#c5d05)

### 填空 4 · SRAM容量 {#c5f04}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 5–6 页</p>

::: {.question}
**题目**

根据图 5-44 给出的 SRAM 芯片引脚，判断其容量。

![原题图 5-44，SRAM 数据线、地址线和控制脚](assets/fig-5-44.png)
:::

<details class="answer">
<summary>展开解答</summary>

图5-44地址引脚A12～A0共13根，故有2¹³个地址；每地址D7～D0为8位，容量=8K×8bit=8KiB=64Kbit。地址脚13根不是13字节。

</details>

### 填空 7 · DRAM芯片数 {#c5f07}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 6 页</p>

::: {.question}
**题目**

采用容量为 64K×1b 的 DRAM 芯片构成地址为 00000H～7FFFFH 的内存，需要多少片？
:::

<details class="answer">
<summary>展开解答</summary>

00000H～7FFFFH共80000H=512KiB=4Mbit。每片64K×1bit=64Kbit，故需4M/64K=64片。也可按位宽并8片成为64K×8，再按容量串8组，共8×8=64片。

**按芯片组验算。** 每 8 片 64K×1 bit 拼成 64 KiB，512 KiB 需要 8 组。

</details>

### 填空 8 · 图5-45译码地址范围 {#c5f08}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 6 页</p>

::: {.question}
**题目**

根据图 5-45 的译码电路，填写 74LS138 输出 Y0、Y3、Y5、Y7 对应的内存地址范围。

![原题图 5-45，74LS138 地址译码](assets/fig-5-45.png)
:::

<details class="answer">
<summary>展开解答</summary>

图中CBA接A15、A14、A13；/G2A=A18，/G2B=A19或A16，因此使能要求A18=0、A19=0、A16=0。G1由/MEMR、/MEMW与非得到，在有效读或写周期为1。A17未参与译码，故每个输出均有两段镜像地址，不能漏掉。

有效存储器访问时：/Y0选择00000H～01FFFH及20000H～21FFFH；/Y3选择06000H～07FFFH及26000H～27FFFH；/Y5选择0A000H～0BFFFH及2A000H～2BFFFH；/Y7选择0E000H～0FFFFH及2E000H～2FFFFH。若默认A17=0，只会得到每项的第一段，完整译码分析应同时给出镜像。

</details>

### 简答 3 · 128KiB由2164A组成 {#c5s03}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 6 页</p>

::: {.question}
**题目**

微型机内存 RAM 区的容量为 128KB。若用 2164A 芯片构成，需要多少片 2164A？至少需多少根地址线？其中分别有多少根用于片内寻址和片选译码？
:::

<details class="answer">
<summary>展开解答</summary>

2164A是64K×1bit DRAM。128KiB=128K×8bit，需要(128K/64K)×8=16片。全局按字节寻址需要17根地址线，其中每片容量对应16位片内地址，另1位用于选择两个64KiB组。DRAM行列复用后，每片物理地址引脚通常仅8根，分别送行/列地址，由/RAS、/CAS锁存；“16位片内地址信息”不能误说成“芯片必有16根地址脚”。

</details>

### 设计 2 · 8086的8KiB ROM和8KiB RAM {#c5d02}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 7 页</p>

::: {.question}
**题目**

某 8086 系统用 EPROM 2764 和 SRAM 6264 组成 16KB 内存，ROM 地址为 FE000H～FFFFFH，RAM 地址为 F0000H～F1FFFH。用 74LS138 设计该内存电路。
:::

<details class="answer">
<summary>展开解答</summary>

ROM要求FE000H～FFFFFH，RAM要求F0000H～F1FFFH，各8KiB。器件为2764（8K×8）和6264（8K×8）。8086有16位数据总线，使用低字节、高字节两个存储体：ROM用2片2764，RAM用2片6264，共4片，每片仅使用4KiB。

连接方法：系统A1～A12接各芯片A0～A11，芯片A12固定0，未用的一半容量不映射；低体D0～D7接CPU D0～D7，高体D0～D7接CPU D8～D15。高地址先检查A19～A16=1111，再令74LS138的CBA接A15、A14、A13；/Y0覆盖F0000H～F1FFFH作为RAM区域选择，/Y7覆盖FE000H～FFFFFH作为ROM区域选择。74LS138高有效使能G1接高4位全1的与逻辑，两低有效使能接0。

设/R为相应区域选择，则低体/CS=/R OR A0，高体/CS=/R OR /BHE。A0=0允许低体，/BHE=0允许高体；字地址为偶数时两体可同时选中。ROM的/OE接/MEMR；RAM的/OE接/MEMR、/WE接/MEMW；6264的高有效CS2接1。2764编程相关引脚置于读模式所需电平。

易错：若将CPU A0直接接所有芯片A0而忽略双体选择，将不能正确实现8086的字节/字访问。用2片8K芯片却声称全部容量都落在8KiB区域内，也不成立，必须说明本设计使用半片容量。

图中 L_A 表示用 ALE 锁存后的地址，/L_BHE 表示锁存后的低有效 /BHE。不要直接拿 AD0 或 /BHE/S7 在数据阶段做片选。

![8086 双存储体完整接线：ALE 地址锁存、74LS138 译码、奇偶片选和 4 片 ROM／RAM](assets/c5d02-solution.svg)

</details>

### 设计 5 · 8088存储器的地址重叠与译码 {#c5d05}

<p class="source">指定作业 · 1-6章习题.pdf · PDF 第 7 页</p>

::: {.question}
**题目**

为某 8088 系统设计内存。ROM 地址范围为 FC000H～FFFFFH，RAM 地址范围为 E0000H～FFFFFH。使用的 ROM 和 SRAM 芯片引脚见图 5-46。

![原题图 5-46，ROM 与 RAM 的主要引脚](assets/fig-5-46.png)

![本题扫描局部，两个地址范围均止于 FFFFFH](assets/fig-5-46-statement.png)
:::

<details class="answer">
<summary>展开解答</summary>

**先检查冲突。** ROM 区大小为 FFFFFH − FC000H ＋ 1＝4000H，即 16 KiB。RAM 区共 20000H，即 128 KiB。ROM 区完全落在 RAM 区末端。同一存储器周期内，同一地址只能选中一个读出器件。若两者都要在同一地址完整可访问，必须增设银行选择信号或改地址表。

**方案一 · 固定映射，ROM 优先。** RAM 实际可用 E0000H～FBFFFH，共 112 KiB。用两片 8 KiB ROM 和四片 32 KiB SRAM，最后一片 SRAM 使用低 16 KiB。图 5-46 给出 ROM 的 A0～A12，故单片是 2¹³×8 bit＝8 KiB。

|器件|固定地址范围|片选条件|
|---|---|---|
|RAM0|E0000H～E7FFFH|74LS138 的 Y4 低|
|RAM1|E8000H～EFFFFH|Y5 低|
|RAM2|F0000H～F7FFFH|Y6 低|
|RAM3|F8000H～FBFFFH|Y7 低且 A14＝0|
|ROM0|FC000H～FDFFFH|Y7 低且 A14＝1、A13＝0|
|ROM1|FE000H～FFFFFH|Y7 低且 A14＝1、A13＝1|

```text
8088 已锁存地址 A19,A18 ── 与门 ── G1
            A17,A16,A15 ── C,B,A ┐
         /G2A、/G2B 接低 ──────── 74LS138
                       /Y4～/Y6 ── RAM0～RAM2 的 /CS
                           /Y7 ── 再用 A14、A13 分出 RAM3、ROM0、ROM1
```

D0～D7 并联到各片。每片 SRAM 的 A0～A14 接系统 A0～A14，每片 ROM 的 A0～A12 接系统 A0～A12。ROM 与 SRAM 的 /OE 接 /MEMR，SRAM 的 /WE 接 /MEMW。以 **0 表示低有效被选中**，可直接写 `/CS_RAM3 = /Y7 OR A14`、`/CS_ROM0 = /Y7 OR ¬A14 OR A13`、`/CS_ROM1 = /Y7 OR ¬A14 OR ¬A13`。校验边界 `FBFFFH → FC000H → FE000H → FFFFFH`，依次应为 RAM3、ROM0、ROM1、ROM1。

**方案二 · 银行切换。** 如果必须保留完整 128 KiB RAM，加入一位银行选择 B。只在重叠区使用 B：B＝0 时选 ROM，B＝1 时选 RAM3。非重叠区始终照常选 RAM。上电默认选 ROM，使 8088 能从 FFFF0H 的复位入口取指。写切换程序时应让执行位置处于切换后仍可见的地址区。

</details>

### 第 5 章 · 录音重点补题 {#recording-drills-5}

按本次课堂复习要求自测。点击「展开解答」核对；旧作业题号不变。

#### 补题 1 · 看接线反推范围：哪根高位造成镜像 {#recording-drills-5-1}

::: {.question}
**题目**

8088 接一片 `8K×8` ROM，A0–A12 直连。低有效 `/CS` 在 `A19…A17=101` 且 `A15…A13=010` 时有效，A16 未参与译码；ROM 只响应存储器读。列出完整地址范围。
:::

<details class="answer">
<summary>展开解答</summary>

片内低 13 位对应 `0000H–1FFFH`。A16=0 时范围 `A4000H–A5FFFH`；A16=1 时范围 `B4000H–B5FFFH`。是同一片 ROM 的两个窗口，不是 16 KiB 物理容量。

</details>

#### 补题 2 · 按目标地址设计：先扩位，再扩字 {#recording-drills-5-2}

::: {.question}
**题目**

8088 用 `8K×4` SRAM 组成 32 KiB，映射到 `40000H–47FFFH`。求片数并写明 A、D、/CS、/OE、/WE 怎样接。
:::

<details class="answer">
<summary>展开解答</summary>

每组两片扩成 `8K×8`；四组共 **8 片**。所有芯片 A0–A12 接片内地址；组内一片接 D0–D3，一片接 D4–D7，两片共用同一 `/CS`。用 A13、A14 选四组，A19–A15=`01000` 限定窗口；`/OE` 接低有效存储器读，`/WE` 接低有效存储器写。

</details>

#### 补题 3 · 同一译码思路：ROM 与 RAM 放进两个窗口 {#recording-drills-5-3}

::: {.question}
**题目**

8088 用一片 `8K×8` ROM 放 `E0000H–E1FFFH`，一片 `8K×8` RAM 放 `E2000H–E3FFFH`。怎样用一根不同的地址线区分两片？ROM 的写控制怎么处理？
:::

<details class="answer">
<summary>展开解答</summary>

两片 A0–A12 到芯片地址、D0–D7 到总线。以 A19–A14=`111000` 作共同使能，再用 A13 区分：0 选 ROM、1 选 RAM。存储器读接 `/OE`；只有 RAM `/WE` 接存储器写，ROM 若有编程／写使能引脚，正常读模式按器件规格保持无效。

</details>
