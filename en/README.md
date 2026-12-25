# Sun Xue, Zero-Cost Install (English edition)

[简体中文](../前言.md) ｜ English

> "The best thing about Sun Xue is that it installs at zero cost. It's like AI: you distill the skill and install it."
>
> Justin Sun, [William Joy interview 25:34](https://www.youtube.com/watch?v=o9Jn__LGGI4&t=1534s)

"Sun Xue" (孙学) is Justin Sun's name for his own way of thinking. He describes it as an operating system upgrade for your brain. This book takes the parts you can act on and turns each one into an AI how-to you can follow.

The Chinese edition is the source. Six pages are in English: 0.1, 1.1, 1.2, 1.3, 1.6 and 3.5. The other 25 guides are in Chinese only. They are listed below with a one-line summary and a link to the Chinese page, and your browser or your AI can translate them well enough to follow.

Quotes on these pages are translated from the Chinese transcripts. The original Chinese wording and the video timestamps are on the linked Chinese pages and in the full transcripts.

## Who this is for

You have used a chat AI such as ChatGPT, and you have not yet let an AI work on the files on your own computer. Start with [0.1](0.1-setup.md). You need a Mac or a Windows PC. You do not need to code.

If you already use Claude Code, Codex, Antigravity CLI (`agy`) or a similar agent, skip 0.1, pick a guide and paste its prompt.

## How each guide works

- It opens with what Sun said, with a timestamp that jumps to that point in the video.
- "What you end up with" shows a real output from running the prompt, translated into English. People and source material in the examples are made up.
- "Let your AI set it up" is a prompt to paste into your agent.
- "Step by step" is the same job done by hand.
- "Tools" has two columns. "Recommended" is what worked best in testing. "Works in mainland China" needs no foreign network, phone number or card, and any condition is written next to it.

## Install it into your agent

```bash
npx skills add wousp112/awesome-justin-sun-ideas-to-ai-howto -g
```

Tick the tool you use with Space and press Enter, then press Enter again for the installation method. `Proceed with installation anyway?` starts on No, so press `←` to choose Yes, or nothing is installed. It asks because a [security scan](https://www.skills.sh/wousp112/awesome-justin-sun-ideas-to-ai-howto/justin-sun-ideas/security/snyk) gave the skill one medium warning: it has the AI search the web for prices and job requirements, so the AI may read pages written by strangers.

Then say "help me think this through the Sun Xue way". It asks about your situation and gives you two or three paths plus a small experiment you can back out of. It answers in the language you write in.

No Node.js, or using a web chat AI: copy [AGENT.md](../AGENT.md) into the chat, or let an AI with web access read

```
https://raw.githubusercontent.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/main/AGENT.md
```

## Contents

Guides with an English page are marked EN.

Chapter 0

- [0.1 Install an AI that can work on your computer](0.1-setup.md) EN

Chapter 1, Put AI into everything

- [1.1 Put your life on AI](1.1-ai-your-life.md) EN. A folder your AI reads every day to write a daily report.
- [1.2 You can start with no money](1.2-start-with-no-money.md) EN. One repetitive chore handed to a free AI tier.
- [1.3 Trust AI one hundred percent](1.3-trust-ai.md) EN. Three models answer one question, side by side.
- [1.4 Only machine-readable things count](../第1章/机器读得懂.md). Your most used documents converted to Markdown.
- [1.5 Let the machine verify](../第1章/让机器验证.md). A Lean proof written by AI and checked by the machine.
- [1.6 Free compute](1.6-free-compute.md) EN. A one-off job on a free GPU, results ready to download.
- [1.7 Use a different door for sensitive topics](../第1章/敏感话题换入口.md). A table of what you talk to AI about and which entry point each one gets.

Chapter 2, Arm yourself with theory

- [2.1 Upgrade the operating system first](../第2章/升级操作系统.md). One belief written down, with sources for and against.
- [2.2 Zero-cost install](../第2章/零成本安装.md). Your own method packaged as an AI skill.
- [2.3 Small ego](../第2章/small-ego.md). An AI that argues the other side.
- [2.4 The game gets patched](../第2章/游戏版本更新.md). A few first-hand sources, and an AI that reads them for changes.
- [2.5 Fill what you lack](../第2章/缺啥补啥.md). A mock deliverable in a real job's format, and your biggest gap.
- [2.6 Old-money assets and new-money assets](../第2章/老登和新登.md). An inventory of your money, skills and information sources.
- [2.7 A hybrid of three people](../第2章/三个人的hybrid.md). A table of three people you know well and the one thing you take from each.

Chapter 3, Opportunity

- [3.1 Look for business worldwide](../第3章/商机全球找.md). One problem overseas users keep complaining about, and a one-page pitch.
- [3.2 Scout first, bet later](../第3章/先探路再下注.md). A comparison table of candidates and the first one to try.
- [3.3 Go where the water and grass are](../第3章/逐水草而居.md). The cities where your kind of opportunity clusters.
- [3.4 Content and investing are not either-or](../第3章/内容和投资.md). Two folders, kept apart and compared now and then.
- [3.5 Cross-border pricing](3.5-cross-border-pricing.md) EN. A table showing the cheapest way for you to buy one membership.
- [3.6 Find AI applications in data](../第3章/从数据找应用.md). A dataset nobody uses, and what you could do with it.
- [3.7 Back your gut with numbers](../第3章/直觉配数据.md). One hunch, and three numbers with the pass and fail lines set in advance.

Chapter 4, Body and freedom

- [4.1 Your body is your capital](../第4章/身体是本钱.md). Wearable data handed to AI to watch the trend.
- [4.2 Instrument your health first](../第4章/健康先埋点.md). A table of lab results and questions for your doctor.
- [4.3 Freedom first, wealth after](../第4章/先自由后财富.md). Your minimum monthly spend and your buffer, worked out, plus a check for money spent to impress others.
- [4.4 Create more, consume less](../第4章/多创造少消费.md). One tutorial, published.
- [4.5 Give the goal a check-in date](../第4章/定个验收日.md). A file with your starting number, target, date and how it will be measured.

Chapter 5, Placing bets

- [5.1 From ignoring to watching closely](../第5章/密切关注.md). Signals for one long-term risk and the sources you subscribed to.
- [5.2 Move coins to an address that has never signed](../第5章/币进掩体.md). Which of your Bitcoin addresses have exposed their public key.
- [5.3 Bearish, and still not short](../第5章/判断日志.md). Views and positions logged separately and reviewed later.
- [5.4 Attack yourself with each new model](../第5章/新模型先攻自己.md). A list of weak spots in how you hold crypto, rechecked whenever a new model comes out.

Appendix

- [Tool table](../工具总表.md), Chinese. Every tool in the book with price, mainland China access and the date it was last checked.
- [Templates](../模板/README.md), Chinese.
- Transcripts, Chinese, timestamped: [Alan Shao interview](../邵艾伦/全文.md), [William Joy interview, part one](../金明/全文.md) and [part two](../金明/下半场全文.md). English original with Chinese translation, checked against the audio: [Kevin Follonier interview](../Kevin/全文.md). How they were made is in [全文说明](../全文说明.md).

Chapter 5 covers positions and markets. Those views are Justin Sun's own. The guides there help you record, research and review. They do not tell you what to buy or sell.
