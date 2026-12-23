<p align="center">
  <a href="en/README.md">
    <picture><source media="(prefers-color-scheme: dark)" srcset="assets/cover_dark.png"><img src="assets/cover.png" width="600" alt="Sun Xue, Zero-Cost Install"></picture></a>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/title_en_dark.svg"><img src="assets/title_en.svg" alt="Sun Xue, Zero-Cost Install"></picture>
  <br>
  High-ROI AI how-tos built on Justin Sun's own words, with source timestamps and practical results
</p>

<p align="center">
  <a href="en/README.md">
    <img src="assets/btn_read_en.svg" height="45" alt="Start reading"></a>
  <a href="#install-it-into-your-agent">
    <img src="assets/btn_agent_en.svg" height="45" alt="Install skill"></a>
</p>

<p align="center">
  <a href="README.md">简体中文</a>
  ｜
  English
  ｜
  <a href="en/README.md#contents">Contents</a>
  ｜
  <a href="工具总表.md">Tool table</a>
  ｜
  <a href="https://x.com/qi9098">Author on X</a>
</p>

## What is Sun Xue

Justin Sun is the founder of TRON. In three long interviews he explains how he runs his life with AI, how he looks for opportunities, and how he handles money and health. He calls this way of thinking Sun Xue (孙学, roughly "Sun studies"). He says its best feature is that it installs at zero cost, like distilling a skill into an AI ([00:25:41](https://www.youtube.com/watch?v=o9Jn__LGGI4&t=1541s), in Chinese).

This repo turns the parts you can act on into 30 AI how-tos. Each one starts with his original quote and a video timestamp, then gives you a prompt to paste into your AI agent, followed by manual steps for the same task. You don't need to write code.

The Chinese edition is the source. The setup page and guides 1.1, 1.2, 1.3, 1.6 and 3.5 are translated so far, all linked below.

## Start here

| Goal | Page | Result |
| --- | --- | --- |
| Turn quick notes and photos into a daily review | [1.1 Put your life on AI](en/1.1-ai-your-life.md) | One local folder, and an AI that writes the report when you ask |
| See what the whole book covers | [English preface and contents](en/README.md) | Five chapters, each guide with a one-line summary |
| Hand off one repetitive chore for free | [1.2 You can start with no money](en/1.2-start-with-no-money.md) | A workflow file your AI follows from then on |
| Set up your first agent from scratch | [0.1 Install an AI that can work on your computer](en/0.1-setup.md) | An agent that reads and writes local files, so every prompt in the book works |
| Pick a tool by price | [Tool table](工具总表.md), in Chinese | Price, access from mainland China, and the date each row was checked |
| Settle something you keep putting off | [1.3 Trust AI one hundred percent](en/1.3-trust-ai.md) | Three models' answers, ordered from bold to cautious |
| Transcribe a pile of recordings without a GPU | [1.6 Free compute](en/1.6-free-compute.md) | One transcript per recording, made on a free Google Colab or ModelScope GPU |
| Compare AI plan prices across regions and channels | [3.5 Cross-border pricing](en/3.5-cross-border-pricing.md) | A checklist for web, app-store, regional and intro pricing |

The other 25 guides, the [mind map](思维导图.md) and the notes on each interview are in Chinese for now.

## Install it into your agent

<p>
  <img src="assets/badge_claude_code.svg" alt="Claude Code">
  <img src="assets/badge_codex.svg" alt="Codex">
  <img src="assets/badge_antigravity_cli.svg" alt="Antigravity CLI">
  <img src="assets/badge_kimi_code.svg" alt="Kimi Code">
  <img src="assets/badge_qwen_code.svg" alt="Qwen Code">
</p>

If you already use one of these, you can install the ideas from the whole book and ask for advice the Sun Xue way. It replies in your language.

1. Run this in a terminal and pick the agent you use:

```bash
npx skills add wousp112/awesome-justin-sun-ideas-to-ai-howto
```

2. Open a new chat and describe your situation, for example:

```text
Help me think this through the Sun Xue way.
I'm 26, I run community for a small crypto startup in Lisbon,
I'm bored and wonder if I should leave the industry.
I have about 5 hours a week and no savings to burn.
```

3. It puts two or three options in a table, recommends one with the quotes and timestamps it relied on, and gives you a small, reversible experiment. When you've tried it, post the result in the same chat so it can adjust the plan.

<details>
<summary>See a real answer</summary>

Run in Claude Code on 2026-12-23 with the message above. Cuts are marked with an ellipsis.

---

You're deciding whether to leave crypto, but you don't yet know whether you're bored of the industry, the company or community work itself. With about 5 hours a week and no savings, keep the job while you find out.

#### Three routes

| Route | What you do | What you could get | Biggest unknown |
|---|---|---|---|
| A. Change the work, stay put | Take on something next to community at your startup, such as product research, partnerships or growth data | A new skill, paid for, and quickest to try | Whether a small company will let you |
| B. Scout outside while employed | Talk to people in other roles and industries, and try a sample task | A real comparison before you move | How well your experience transfers |
| C. Same role, new industry | Apply for community jobs outside crypto | A clean test of whether crypto is the problem | You may be just as bored, and pay could drop |

I'd take B, and use A as one of the options you scout. It fits your hours, costs you no income, and can tell the three kinds of boredom apart. Sun's advice for big choices is to look widely first. His example is flats: "Don't make a decision, look at 100 homes. This is the most critical part." (my translation from Chinese, [Alan Shao interview, 00:40:33](https://www.youtube.com/watch?v=0Z-vhBvBmUY&t=2433s)). You don't need 100, but you need more than the one you're in.

Boredom is also worth taking seriously: "If you going to build in an industry for a long time, you better still keep this kind of the fun in yourself." ([Kevin Follonier interview, 00:11:30](https://www.youtube.com/watch?v=Iwz8DRbwtR8&t=690s)). Those are his views; the plan here is my design for your situation.

#### A small experiment

1. List what you did at work recently and mark each item "want more", "fine" or "drained".
2. Pick three directions: one new function in crypto, community in another industry, and one thing you're curious about for no practical reason.
3. For each, talk to a couple of people who do it. Ask what last week looked like, what's dull about it and how someone gets in.
4. For each, make one small sample, such as a teardown of a community, a short user research summary or a partnership pitch. Use only material you're free to share.
5. Compare them: did you want to keep going, did anyone respond with interest, and could you get in without a pay cut?

Keep going with a direction if you find yourself working on it unprompted and someone offers a next step, like an intro, a trial task or an interview.

Change direction if the sample feels like a chore or every route in requires money or unpaid time you don't have. If all the outside options bore you too, look harder at your current role or company.

To back out, just stop. You haven't resigned or spent anything.

...

---

</details>

### Troubleshooting

- Stuck downloading, or `Clone timed out`: run this instead. It only downloads the skill folder.

```bash
npx skills add wousp112/awesome-justin-sun-ideas-to-ai-howto/skills/justin-sun-ideas
```

- No Node.js, or you use a web chat AI: paste all of [AGENT.md](AGENT.md) into the chat, then describe your situation. An AI with web access can read this URL directly.

```text
https://raw.githubusercontent.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/main/AGENT.md
```

- Installed but nothing happens: open a new chat and start with "use the justin-sun-ideas skill".

## Sources

| Interview | Host | Length | What it covers |
| --- | --- | --- | --- |
| [How young people can win in the AI era](https://www.youtube.com/watch?v=0Z-vhBvBmUY) | [Alan Shao @AlanShao111](https://x.com/AlanShao111) | 4 h 22 min | Using AI in daily life, cross-border pricing, free compute, health, freedom |
| [The AI golden age: where should ordinary people bet?](https://www.youtube.com/watch?v=o9Jn__LGGI4) | William Joy (金明) | 47 min | Quantum risk to Bitcoin, US debt, AI applications, health data, his own positions |
| [Beyond the controversy: the best way to evolve](https://www.youtube.com/watch?v=lFnc_92IeEI) | William Joy (金明) | 36 min | Part two of the same interview. Learning from Buffett, Musk and Trump, deciding with Claude, his body-fat plan |
| [Crypto Billionaire Justin Sun: “I Own NOTHING but Crypto!”](https://www.youtube.com/watch?v=Iwz8DRbwtR8) | [Kevin Follonier @KevinWSHPod](https://x.com/KevinWSHPod), When Shift Happens E199 | 75 min, English | The banana, the Buffett lunch, why TRON carries so much USDT, staying 100% in crypto, DeFi security, asking Claude |

The full transcripts have a timestamp on every line: [Alan Shao](邵艾伦/全文.md), [William Joy part one](金明/全文.md), [part two](金明/下半场全文.md) and [When Shift Happens](Kevin/全文.md). The first three are in Chinese. The last one keeps the English original next to the Chinese translation.

The Chinese transcripts were made with Gemini and spot-checked against the audio. The When Shift Happens transcript started from YouTube's auto captions and was then checked against the full audio. Quotes from the Chinese interviews are translated, so check the Chinese wording and the video before citing them. The positions he describes are his own. The guides teach you to record and review your own judgments, and they do not tell you what to buy or sell.

## Updates and contributing

Prices and links are rechecked every two weeks, following the [checklist](CHECKLIST.md). Changes are logged in [CHANGELOG](CHANGELOG.md), in Chinese.

Updates and discussion are on the author's X at [@qi9098](https://x.com/qi9098), and in the [wousp AI group](https://x.com/i/chat/group_join/g2060761523975270554/1zZ720v4C2) on X (requires an X account and approval).

To report a wrong quote, timestamp, link or price, open a [correction issue](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/issues/new?template=correction.yml). To suggest a tool, open a [tool issue](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/issues/new?template=tool.yml). Writing rules are in [CONTRIBUTING](CONTRIBUTING.md), in Chinese.

## Sponsors

The book is free to read and has no sponsors yet. This is where a sponsor's name, link and one-line description will go.

> Want to sponsor it? Open a [sponsorship issue](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/issues/new?template=sponsor.yml) and say who you are and what you'd like to show here. Issues are public, so for anything you'd rather not post in the open, reach the author on X at [@qi9098](https://x.com/qi9098). For now this is only a conversation, and no money is involved.

This slot is the only thing a sponsor gets. Which tools the guides recommend and how the tool table is ordered still depend on how well the tools work. Nothing promotional goes into [AGENT.md](AGENT.md) or the skill.

## License

Everything except the interview transcripts is [CC BY 4.0](LICENSE). The interviews belong to their original creators. [NOTICE](NOTICE.md) lists the files that are not covered.
