## 单片机作业一 · 画最小系统 {#mcu-minimum}

::: {.question}
**题目**

画出 AT89C51 的最小系统。采用 DIP-40 封装、+5 V 供电，程序存于片内 Flash。标明供电、晶振、复位和 EA 的接法，并说明上电后如何开始执行。
:::

<details class="answer">
<summary>展开画法与对照图</summary>

<p class="mobile-hint">可左右滑动查看全图。</p>

::: {.drawing tabindex="0" role="region" aria-label="AT89C51 最小系统电路图"}
![AT89C51 最小系统，引脚 40 接 +5 V，20 接地，31 接高电平，18 与 19 跨接晶体，9 接 RC 高电平复位](assets/mcu-minimum.png)
:::

1. **供电。** 40 脚 VCC 接 +5 V，20 脚 GND 接地。在芯片供电脚旁跨接 100 nF 去耦电容。
2. **时钟。** 12 MHz 晶体跨接 XTAL1（19）与 XTAL2（18）。两端各接一个约 30 pF 的负载电容到地。例图按课堂常见值，实物用值由晶体和手册决定。
3. **复位。** +5 V → 10 μF 电容 → RST（9）。RST 再通过 10 kΩ 下拉到地。电解电容正端接 +5 V。上电瞬间 RST 为高，随后回到低电平，芯片从 PC＝0000H 继续取指。振荡器工作时，RST 的高电平需覆盖至少两个机器周期。
4. **片内程序。** EA（31）接 +5 V。只使用片内 Flash 时，ALE（30）、/PSEN（29）可留空。

**另一种画法。** 要加手动复位，可从 +5 V 通过按钮和约 1 kΩ 串联电阻接到 RST，保留原 RC。若题目改成无片内程序存储器的 8031，应把 EA 接低，再画外部程序存储器、P0 地址锁存器和 /PSEN 读选通。

**交卷前沿着节点核对。** 晶振横跨 18、19，两只负载电容各接一端。RST 下拉，电容接正电源，EA 上拉，所有 GND 共地。

来源为 `MCU1.PPT` 第 15–26 页。图按 AT89C51 标脚，手册的外部时钟接法为驱动 XTAL1、XTAL2 悬空。 [AT89C51 芯片手册，第 1、3–4 页](https://ww1.microchip.com/downloads/en/devicedoc/doc0265.pdf)

</details>

## 单片机作业二 · 画存储结构 {#mcu-memory}

::: {.question}
**题目**

画出 AT89C51 的存储器结构。标出程序存储器、片内 RAM 与 SFR、片外数据存储器的地址范围。分别说明 EA＝1 和 EA＝0 的程序存储器映射，并标出片内 RAM 的三个区域。
:::

<details class="answer">
<summary>展开画法与对照图</summary>

<p class="mobile-hint">可左右滑动查看全图。</p>

::: {.drawing tabindex="0" role="region" aria-label="AT89C51 存储结构图"}
![AT89C51 三套存储地址，程序空间 64 KiB、内部 RAM 与 SFR、片外数据空间 64 KiB](assets/mcu-memory.png)
:::

**第一栏 · 程序空间 CODE。** PC 是 16 位，所以逻辑范围是 0000H～FFFFH，共 64 KiB。EA＝1 时，0000H～0FFFH 是片内 4 KiB Flash，1000H～FFFFH 要访问片外程序存储器。EA＝0 时，整个范围内的取指都走片外。DATA、XDATA 有各自的访问路径。

**第二栏 · 片内 RAM 与 SFR。** 先写 00H～7FH 共 128 B，再从低地址向上分三层。

|地址|用途|写进图里的细节|
|---|---|---|
|00H～1FH|工作寄存器区|00H～07H、08H～0FH、10H～17H、18H～1FH 四组，每组 R0～R7|
|20H～2FH|位寻址区|16 B＝128 位，位地址独立编号 00H～7FH，也可按字节访问|
|30H～7FH|通用 RAM 区|可放变量或栈。例：设 SP＝2FH，则下一次压栈写 30H|
|80H～FFH|SFR 直接地址|寄存器分布在部分地址，例如 SP＝81H、PSW＝D0H、ACC＝E0H。经典 AT89C51 的片内 RAM 止于 7FH|

00H～7FH 的片内 RAM 可用直接或寄存器间接寻址。字节访问 SFR 用直接寻址，可位寻址的 SFR 还可以访问单个位。AT89C52 的 80H～FFH 增设了 128 B RAM，走寄存器间接寻址；同一数值范围内的 SFR 仍走直接寻址。

**第三栏 · 片外数据空间 XDATA。** 0000H～FFFFH，共 64 KiB 可寻址。以 16 位地址方式访问时，DPTR 给出地址，MOVX 经 /RD、/WR 访问外部数据。访问片外程序时则用 /PSEN；CODE 与 XDATA 的 0000H 可以同时存在。

|访问举例|实际访问的空间|
|---|---|
|`MOV A,30H`|片内 RAM 的 30H 字节|
|`MOV A,90H`|直接地址 90H，对应 P1 的 SFR|
|`MOVX A,@DPTR`|片外数据空间，地址是 DPTR|
|`MOVC A,@A+DPTR`|程序空间查表，地址是 DPTR 加 A|

**交卷前核对。** 程序空间和片外数据各写一次 0000H～FFFFH。标出 0FFFH 与 1000H 的分界。对片内区域标齐 1FH/20H、2FH/30H、7FH/80H，并把位地址和字节地址分开写。

来源为 `MCU1.PPT` 第 27–46、49–51 页，以及 `MCU2.PPT` 第 7–14、29–30 页。

</details>
