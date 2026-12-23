<p align="center">
  <a href="前言.md">
    <picture><source media="(prefers-color-scheme: dark)" srcset="assets/cover_dark.png"><img src="assets/cover.png" width="600" alt="孙学，零成本安装"></picture></a>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/title_dark.svg"><img src="assets/title.svg" alt="孙学，零成本安装"></picture>
  <br>
  原话可查、照着做就有结果的 AI 高 ROI 实战手册
</p>

<p align="center">
  <a href="前言.md">
    <img src="assets/btn_read.svg" height="45" alt="开始阅读"></a>
  <a href="#装进-agent">
    <img src="assets/btn_agent.svg" height="45" alt="装进 Agent"></a>
</p>

<p align="center">
  简体中文
  ｜
  <a href="README.en.md">English</a>
  ｜
  <a href="前言.md#目录">完整目录</a>
  ｜
  <a href="工具总表.md">工具总表</a>
  ｜
  <a href="https://x.com/qi9098">作者的 X</a>
</p>

## 孙学是什么

孙宇晨是波场 TRON 的创始人。他在三期长访谈里讲了自己怎么用 AI 过日子，怎么找机会，怎么管钱和身体。他管这套想法叫孙学，说它 “最合适的一点就是零成本安装”，写给 “中国最普通最普通的年轻人”（[00:25:41](https://www.youtube.com/watch?v=o9Jn__LGGI4&t=1541s)）。

这个仓库把其中能动手的部分写成 30 篇教程。每篇先放他的原话和视频时间点，再给一段能直接复制给 AI 的提示词，后面是一步步的手动做法。不会写代码也能照着做。

下面两张图是照真实运行的记录画的，点开就是那一篇。

<p align="center">
  <a href="第1章/生活AI化.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/demo1_dark.gif"><img src="assets/demo1.gif" width="395" alt="1.1 把生活 AI 化：发一段提示词，AI 建好文件夹，再把随手记写成日报"></picture></a>
  <a href="第1章/百分之百相信AI.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/demo2_dark.gif"><img src="assets/demo2.gif" width="395" alt="1.3 百分之百相信 AI：同一个问题问三个模型，先试中间那个方案"></picture></a>
</p>

## 先看这几篇

| 想做什么 | 看哪篇 | 结果 |
| --- | --- | --- |
| 把每天的随手记和照片变成日报 | [1.1 把生活 AI 化](第1章/生活AI化.md) | 一个存资料的文件夹，说一句 “写日报” 就出一份日报 |
| 先看看全书讲什么 | [前言和目录](前言.md) | 五章 30 节，哪节讲什么一页看完 |
| 不花钱，先甩掉一件重复的活 | [1.2 没钱也能开始](第1章/没钱也能开始.md) | 一份流程文件，以后说一句话 AI 就照着做 |
| 装好第一个能动电脑文件的 AI | [0.1 先装一个能动你电脑的 AI](第0章/准备.md) | 一个能读写本地文件的 Agent，后面每篇的提示词都能直接用 |
| 挑工具，看价格和国内能不能用 | [工具总表](工具总表.md) | 每个工具的价格、国内能不能直接用、哪天核实的 |
| 给拖着没定的事拿个主意 | [1.3 百分之百相信 AI](第1章/百分之百相信AI.md) | 三个模型的回答从大胆到保守排好，先试中间那个 |
| 没有显卡，想转录一批录音 | [1.6 免费算力](第1章/免费算力.md) | 每个录音一份文字稿，用 Colab 或魔搭的免费显卡跑 |

## 装进 Agent

<p>
  <img src="assets/badge_claude_code.svg" alt="Claude Code">
  <img src="assets/badge_codex.svg" alt="Codex">
  <img src="assets/badge_antigravity_cli.svg" alt="Antigravity CLI">
  <img src="assets/badge_kimi_code.svg" alt="Kimi Code">
  <img src="assets/badge_qwen_code.svg" alt="Qwen Code">
</p>

电脑上已经有这类 Agent 的，可以把全书的观点装进去，让它照孙学的思路给你出主意。

1. 在终端运行这一行，按提示选你在用的 Agent：

```bash
npx skills add wousp112/awesome-justin-sun-ideas-to-ai-howto
```

2. 新开一个对话，把处境写清楚，比如：

```text
按孙宇晨的思路帮我想想。
我 29 岁，在二线城市做了五年行政，月薪 7000。
想换工作但不知道换什么，下班后每天大概有一个小时。
```

3. 它会把两三条路摆在一张表里，推荐一条，附上用到的原话和时间点，再给一个能反悔的小实验。做完实验，把结果发回同一个对话，让它接着调。

<details>
<summary>看一份真实回答</summary>

2026-12-23 用上面那段话在 Claude Code 里跑的，省掉的地方写了省略号。

---

你要决定的是往哪个方向换。最卡你的是还没看过足够多的选项，而每天只有一小时，所以先别急着报班或辞职。

| 路 | 要做什么 | 能得到什么 | 最大的不确定 |
| --- | --- | --- | --- |
| 挪到相邻岗位（人事、采购、项目协调、运营支持） | 把行政经历按目标岗位重写，补一两项缺的技能 | 五年经验能带过去一部分，转身最小 | 本地有没有坑位，起薪能否超过 7000 |
| 做会用 AI 的行政或运营 | 拿手头的重复工作练：纪要、表格、通知、流程文档 | 现在的工作就是练习场，能攒出作品 | 本地公司愿不愿意为这个多给钱 |
| 下班接小单（PPT、表格整理、活动策划） | 做两三个样品，找真实的人问价 | 不辞职就能试市场 | 单价可能很低，一小时撑不撑得住 |

#### 我建议

先走第一条，顺手把第二条当加分项练。你有五年经验，从旁边挪一步比从零开始稳。具体挪到哪个岗位，看完招聘信息再定。孙宇晨讲买房时说过 “不要作决定，看 100 套房。这个最关键。”（[邵艾伦那期 00:40:33](https://www.youtube.com/watch?v=0Z-vhBvBmUY&t=2433s)），换工作也可以照这个办法，先看够岗位。

他还说过 “哪个地方我能发挥最大作用，我就去哪个地方。”（[邵艾伦那期 01:24:00](https://www.youtube.com/watch?v=0Z-vhBvBmUY&t=5040s)）。所以搜的时候把省会、邻近大城市和远程岗也扫一眼，搬不搬以后再说。观点是他的，上面三条路和下面的实验是我按你的情况设计的。

#### 一个能反悔的小实验

1. 在招聘软件上收集岗位，三个相邻方向都看，记下薪资、要求、城市、双休情况。
2. 让 AI 归类：哪些要求你已经满足，哪些差一点，哪些差很远。
3. 挑最顺眼的一个方向改一版简历，投几家，再找一两个做这行的人聊聊日常。

产出是一张岗位对比表和一版新简历。

该继续的信号：有个方向薪资明显高于 7000（算上社保、加班和通勤），缺的技能你用业余时间补得上，投出去有人回，聊完你还想干。

该换的信号：薪资和现在差不多，硬性要求卡死（比如必须有相关年限或证书），或者投了一批没回音。先改一次简历，还不行就换下一个方向。

退出很容易：现在的工作照做，停止投递就行。

……

---

</details>

### 安装遇到问题

- 卡在下载，或者提示 `Clone timed out`：换成下面这一行，它只下载 skill 那个文件夹。

```bash
npx skills add wousp112/awesome-justin-sun-ideas-to-ai-howto/skills/justin-sun-ideas
```

- 没装 Node.js，或者用网页版 AI：[AGENT.md](AGENT.md) 是写给 AI 的说明，内容和 skill 一样，整个复制给它，再说处境。能联网的 AI 可以直接读这个地址。

```text
https://raw.githubusercontent.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/main/AGENT.md
```

- 装好了没反应：新开一个对话，开头写上 “用 justin-sun-ideas 这个 skill”。

## 访谈全文

教程里的原话都出自这三期访谈。全文每句带时间，点时间跳到视频，也能整份发给 AI 提问。

- [邵艾伦那期](邵艾伦/README.md)，4 小时 22 分钟。用 AI 过日子，找商机，身体和自由。[全文](邵艾伦/全文.md)，[精华 15 条](邵艾伦/精华.md)
- [金明那期](金明/README.md)上半场，47 分钟。比特币的量子风险，仓位，AI 产业链。[全文](金明/全文.md)，[精华 16 条](金明/精华.md)
- 金明那期下半场，36 分钟。学巴菲特、马斯克和特朗普，和 Claude 一起做决定。[全文](金明/下半场全文.md)，[精华 15 条](金明/下半场精华.md)
- [Kevin 那期](Kevin/README.md)，英文播客 When Shift Happens，75 分钟。香蕉，巴菲特午餐，波场和稳定币，AI 时代的安全。[全文](Kevin/全文.md)，[精华 25 条](Kevin/精华.md)

一张图看完所有观点，打开[思维导图](思维导图.md)。全文是怎么转出来的、哪几处可能听错，写在[全文说明](全文说明.md)里。

## 更新和交流

每两周照[巡检清单](CHECKLIST.md)核一遍价格和链接，改了什么记在[更新记录](CHANGELOG.md)。

平时的更新和实操资源发在作者的 X：[@qi9098](https://x.com/qi9098)。想一起聊 AI 工具，可以申请加入作者的 X 交流群：[wousp 的 AI 交流群](https://x.com/i/chat/group_join/g2060761523975270554/1zZ720v4C2)。需要 X 账号，打开链接提交申请，作者审核后通过。

觉得有用，欢迎在页面右上角点 Star。

## 赞助

这本书免费看，现在还没有赞助方。位置先留在这里，以后放赞助方的名字、链接和一句介绍。

> 想赞助的话，开一个[赞助咨询 issue](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/issues/new?template=sponsor.yml)，说说你是谁、想放什么。issue 谁都看得到，不方便公开讲的，到 X 上联系作者 [@qi9098](https://x.com/qi9098)。现在先聊，不收钱。

赞助能换到的只有这一个位置。教程里推荐哪个工具、工具总表怎么排，照旧按好不好用来，跟谁赞助了没有关系。[AGENT.md](AGENT.md) 和 skill 里不放推广。

## 贡献

原话、时间点、链接或价格不对，开一个[纠错 issue](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/issues/new?template=correction.yml)。想推荐工具，开一个[推荐工具 issue](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/issues/new?template=tool.yml)，写清它对应哪篇教程的哪一步、多少钱、国内能不能用。想直接改，写法和提交方式见 [CONTRIBUTING](CONTRIBUTING.md)。

感谢[每一位贡献者](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/graphs/contributors)：

<p align="left">
    <a href="https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/graphs/contributors">
        <img src="https://contrib.rocks/image?repo=wousp112/awesome-justin-sun-ideas-to-ai-howto" alt="在 GitHub 上看贡献者名单" />
    </a>
</p>

## 许可证

除访谈全文外，本仓库的文字、图片和提示词采用 [CC BY 4.0](LICENSE) 授权，访谈内容版权归原作者。哪些文件不在授权里，见[授权范围](NOTICE.md)。
