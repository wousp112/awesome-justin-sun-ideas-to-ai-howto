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

孙宇晨是波场 TRON 的创始人。他在三期长访谈里讲了自己怎么用 AI 过日子，怎么找机会，怎么管钱和身体。他管这套想法叫孙学，说它 “最合适的一点就是零成本安装”，写给 “中国最普通最普通的年轻人”（[00:25:34](https://www.youtube.com/watch?v=o9Jn__LGGI4&t=1534s)）。

这个仓库把其中能动手的部分写成 30 篇教程。每篇先放他的原话和视频时间点，再给一段能直接复制给 AI 的提示词，后面是一步步的手动做法。不会写代码也能照着做。

下面两张图是照真实运行的记录画的，点开就是那一篇。

<p align="center">
  <a href="第1章/生活AI化.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/demo1_dark.gif"><img src="assets/demo1.gif" width="395" alt="1.1 把生活 AI 化：发一段提示词，AI 建好文件夹，再把随手记写成日报"></picture></a>
  <a href="第1章/百分之百相信AI.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/demo2_dark.gif"><img src="assets/demo2.gif" width="395" alt="1.3 百分之百相信 AI：同一个问题问三个模型，先试中间那个方案"></picture></a>
</p>

## 先看这几篇

| 想做什么 | 看哪篇 | 结果 |
| --- | --- | --- |
| 还没装过能动电脑文件的 AI，先看这篇 | [0.1 先装一个能动你电脑的 AI](第0章/准备.md) | 装好一个 Agent（能读写你电脑文件的 AI），有一条国内网络、不花钱的路，后面每篇的提示词都能直接用 |
| 把每天的随手记和照片变成日报 | [1.1 把生活 AI 化](第1章/生活AI化.md) | 一个存资料的文件夹，说一句 “写日报” 就出一份日报 |
| 先看看全书讲什么 | [前言和目录](前言.md) | 五章 30 节，哪节讲什么一页看完 |
| 不花钱，先甩掉一件重复的活 | [1.2 没钱也能开始](第1章/没钱也能开始.md) | 一份流程文件，以后说一句话 AI 就照着做 |
| 挑工具，看价格和国内能不能用 | [工具总表](工具总表.md) | 每个工具的价格、国内能不能直接用、哪天核实的 |
| 给拖着没定的事拿个主意 | [1.3 百分之百相信 AI](第1章/百分之百相信AI.md) | 三个模型的回答从大胆到保守排好，先试中间那个 |
| 没有显卡，想转录一批录音 | [1.6 免费算力](第1章/免费算力.md) | 每个录音一份文字稿，国内用魔搭，能连 Google 的用 Colab，都是免费显卡 |

## 装进 Agent

第一次来的，先看上面的 0.1，这一节可以跳过。

把全书的观点交给你的 AI，让它照孙学的思路给你出主意。两种用法，挑一种：

- 网页版 AI，比如 ChatGPT、豆包、Kimi：把 [AGENT.md](AGENT.md) 点开，用右上角的复制按钮复制全文，粘贴到对话里。能联网的，可以直接让它读这个地址，国内网络经常打不开，读不到就粘贴：

```text
https://raw.githubusercontent.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/main/AGENT.md
```

- 命令行里的 Agent，比如下面这几个：电脑上装了 [Node.js](https://nodejs.org/zh-cn) 的，在终端运行下面这行。没装就用上面复制粘贴的办法。

```bash
npx skills add wousp112/awesome-justin-sun-ideas-to-ai-howto -g
```

先选你在用的工具，按空格勾上，回车，问装法时直接回车。看到 `Proceed with installation anyway?` 这一句，默认停在 No，按 `←` 选 Yes 再回车，才会装上。它这么问，是因为[安全扫描](https://www.skills.sh/wousp112/awesome-justin-sun-ideas-to-ai-howto/justin-sun-ideas/security/snyk)给这个 skill 标了一条中等提醒：它会让 AI 上网查价格和招聘要求，可能读到别人写的网页。`-g` 是装给整台电脑，在哪个文件夹打开都能用。

<p>
  <img src="assets/badge_claude_code.svg" alt="Claude Code">
  <img src="assets/badge_codex.svg" alt="Codex">
  <img src="assets/badge_antigravity_cli.svg" alt="Antigravity CLI">
  <img src="assets/badge_kimi_code.svg" alt="Kimi Code">
  <img src="assets/badge_qwen_code.svg" alt="Qwen Code">
</p>

然后把处境写清楚。命令行里的 Agent 要新开一个对话再说。比如：

```text
按孙宇晨的思路帮我想想。
我 29 岁，在二线城市做了五年行政，月薪 7000。
想换工作但不知道换什么，下班后每天大概有一个小时。
```

它会把两三条路摆在一张表里，推荐一条，附上用到的原话和时间点，再给一个能反悔的小实验。做完实验，把结果发回同一个对话，让它接着调。

<details>
<summary>看一份真实回答</summary>

2026-12-24 用上面那段话在 Claude Code 里跑的，省掉的地方写了省略号。

---

你要决定的是往哪个方向换。最卡你的是还不知道有哪些选项，每天一小时足够先把它查清楚。

| 路 | 要做什么 | 能得到什么 | 最大的不确定 |
| --- | --- | --- | --- |
| A. 行政往旁边挪：人事、采购、项目协调 | 对照招聘要求补缺口，把行政经历改写成对应的经验 | 门槛较低，五年经验能用上一部分 | 涨薪可能有限 |
| B. 行政加 AI：往运营、流程或数字化支持走 | 用 AI 改造手头的重复工作，攒几个前后对比的例子 | 有拿得出手的作品，留在原公司也用得上 | 你所在城市有没有这类岗位、给多少钱 |
| C. 换赛道：销售、客户成功、跨境电商运营等 | 从头学，先找人聊、接触实际工作 | 收入空间可能更大 | 可能要先降薪，也可能做了才发现不喜欢 |

#### 我推荐先试 B

它不用辞职、不用先花钱，试错了，省下的时间也归你。同时把 A 和 C 的招聘信息一起看了，别只盯一条。孙宇晨讲买房时说 “不要作决定，看 100 套房。这个最关键。”（[邵艾伦那期 00:40:17](https://www.youtube.com/watch?v=0Z-vhBvBmUY&t=2417s)），换工作同理，先看够岗位再挑。

挑的时候可以先凭直觉圈出想做的，再用岗位数量、薪资、要求去核对。他的说法是 “然后我会找一些指标或者数据，来支撑这个直觉。”（[Kevin 那期 00:24:47](https://www.youtube.com/watch?v=Iwz8DRbwtR8&t=1487s)，译文）。

观点是他的，这三条路和下面的实验是我按你的情况设计的。

#### 一个能反悔的小实验

1. 在招聘网站上收 30 条你够得着或想做的岗位，三条路都要有，记下薪资、要求、你缺什么。
2. 列出你这周实际做的行政工作，挑一件最重复的，比如会议纪要、报销核对、通知排版，用 AI 做一遍。公司名、人名、金额先去掉，也确认一下公司允不允许用。
3. 产出两样东西：一张岗位对比表，一页 “原来怎么做、现在怎么做、省了多少” 的说明。
4. 找一两个正在做目标岗位的人，问他们每天实际在干什么、招人看什么。

该继续的信号：本地或可远程的岗位里，有好几个薪资明显高于 7000、要求你补得上，而且改造工作这件事你做着不烦。

该换方向的信号：这类岗位很少或给得不比现在高，或者你一碰就烦。那就回到对比表，从 A 或 C 里挑下一个试。

想退出：停下就行，工作没动，钱也没花。

……

---

</details>

### 安装遇到问题

- 卡在下载，或者提示 `Clone timed out`：换成下面这一行，它只下载 skill 那个文件夹。

```bash
npx skills add wousp112/awesome-justin-sun-ideas-to-ai-howto/skills/justin-sun-ideas -g
```

- 还是连不上，或者电脑没装 Git：用上面第一种办法，把 [AGENT.md](AGENT.md) 复制给它，内容和 skill 一样。
- 提示 `Installation cancelled`：`Proceed with installation anyway?` 那一问选成了 No，再跑一遍，选 Yes。
- 没装 Node.js：也是用第一种办法。
- 装好了没反应：新开一个对话，开头写上 “用 justin-sun-ideas 这个 skill”。

## 访谈全文

教程里的原话都出自这三期访谈。全文每句前面写着时间，开头的目录点时间能跳到视频，也能整份发给 AI 提问。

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

除四份访谈全文外，仓库里的文件都采用 [CC BY 4.0](LICENSE) 授权。访谈全文，还有教程、精华、AGENT.md 和 skill 里引用的访谈原话，版权归原作者，详见[授权范围](NOTICE.md)。
