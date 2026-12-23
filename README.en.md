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
  <a href="工具总表.md">Tool table (Chinese)</a>
  ｜
  <a href="https://x.com/qi9098">Author on X</a>
</p>

## What is Sun Xue

Justin Sun is the founder of TRON. In three long interviews he explains how he runs his life with AI, how he looks for opportunities, and how he handles money and health. He calls this way of thinking Sun Xue (孙学, roughly "Sun studies"). He says its best feature is that it installs at zero cost, like distilling a skill into an AI ([00:25:34](https://www.youtube.com/watch?v=o9Jn__LGGI4&t=1534s), in Chinese).

This repo turns the parts you can act on into 30 AI how-tos. Each one starts with his original quote and a video timestamp, then gives you a prompt to paste into your AI agent, followed by manual steps for the same task. You don't need to write code.

The Chinese edition is the source. The setup page and guides 1.1, 1.2, 1.3, 1.6 and 3.5 are translated so far, all linked below.

## Start here

| Goal | Page | Result |
| --- | --- | --- |
| Start here if you have never set up an AI that can work on your files | [0.1 Install an AI that can work on your computer](en/0.1-setup.md) | An agent (an AI that can read and write files on your computer), so every prompt in the book works |
| Turn quick notes and photos into a daily review | [1.1 Put your life on AI](en/1.1-ai-your-life.md) | One local folder, and an AI that writes the report when you ask |
| See what the whole book covers | [English preface and contents](en/README.md) | Five chapters, each guide with a one-line summary |
| Hand off one repetitive chore for free | [1.2 You can start with no money](en/1.2-start-with-no-money.md) | A workflow file your AI follows from then on |
| Pick a tool by price | [Tool table](工具总表.md), in Chinese | Price, access from mainland China, and the date each row was checked |
| Settle something you keep putting off | [1.3 Trust AI one hundred percent](en/1.3-trust-ai.md) | Three models' answers, ordered from bold to cautious |
| Transcribe a pile of recordings without a GPU | [1.6 Free compute](en/1.6-free-compute.md) | One transcript per recording, made on a free Google Colab or ModelScope GPU |
| Pay less for a membership you already have | [3.5 Cross-border pricing](en/3.5-cross-border-pricing.md) | One table with website, app, yearly and regional prices, and what the terms allow |

The other 25 guides, the [mind map](思维导图.md) and the notes on each interview are in Chinese for now.

## Install it into your agent

New here? Start with 0.1 above and skip this section.

Give your AI the ideas from the whole book and ask for advice the Sun Xue way. Pick one of two ways:

- A web chat AI such as ChatGPT, Claude or Gemini: paste all of [AGENT.md](AGENT.md) into the chat. The file is in Chinese. Paste it as it is, and the AI replies in your language. If it can browse, give it this URL instead:

```text
https://raw.githubusercontent.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/main/AGENT.md
```

- A command-line agent such as the ones below: if you have [Node.js](https://nodejs.org/en), run this in a terminal. Without Node.js, use the first way.

```bash
npx skills add wousp112/awesome-justin-sun-ideas-to-ai-howto -g
```

Tick the tool you use with Space and press Enter, then press Enter again for the installation method. `Proceed with installation anyway?` starts on No, so press `←` to choose Yes, or nothing is installed. It asks because a [security scan](https://www.skills.sh/wousp112/awesome-justin-sun-ideas-to-ai-howto/justin-sun-ideas/security/snyk) gave the skill one medium warning: it has the AI search the web for prices and job requirements, so the AI may read pages written by strangers. `-g` installs it for your whole computer, so it works in every folder.

<p>
  <img src="assets/badge_claude_code.svg" alt="Claude Code">
  <img src="assets/badge_codex.svg" alt="Codex">
  <img src="assets/badge_antigravity_cli.svg" alt="Antigravity CLI">
  <img src="assets/badge_kimi_code.svg" alt="Kimi Code">
  <img src="assets/badge_qwen_code.svg" alt="Qwen Code">
</p>

Then describe your situation. In a command-line agent, open a new chat first. For example:

```text
Help me think this through the Sun Xue way.
I'm 26, I run community for a small crypto startup in Lisbon,
I'm bored and wonder if I should leave the industry.
I have about 5 hours a week and no savings to burn.
```

It puts two or three options in a table, recommends one with the quotes and timestamps it relied on, and gives you a small, reversible experiment. When you've tried it, post the result in the same chat so it can adjust the plan.

<details>
<summary>See a real answer</summary>

Run in Claude Code on 2026-12-24 with the message above. Cuts are marked with an ellipsis.

---

You're deciding whether your boredom is with this job, with community work, or with crypto. With no savings and 5 hours a week, I'd find that out while still being paid.

| Path | What you do | What you get | Biggest unknown |
| --- | --- | --- | --- |
| Reshape your current job | Ask to own something new, such as partnerships, product feedback or growth data | Fresh skills at no income risk | Whether a small startup will let you |
| Scout outside crypto | Talk to people doing jobs you might want, and test one small task from that work | A real comparison, and a way out if you want it | Whether community experience carries over at your pay |
| Move within crypto | Look at other roles or companies in the industry | The easiest switch, since your experience counts | You may be just as bored six months in |

#### What I'd do: scout first, without quitting

I'd take the second path and use the other two as comparisons. Right now you know one job well and the alternatives mostly from outside. Sun's advice is to look widely before committing: "Explore the map, then decide." (translated, [Alan Shao interview 00:45:14](https://www.youtube.com/watch?v=0Z-vhBvBmUY&t=2714s))

Boredom is worth taking seriously too. He says: "If you going to build in an industry for a long time, you better still keep this kind of the fun in yourself." ([Kevin Follonier interview 00:11:50](https://www.youtube.com/watch?v=Iwz8DRbwtR8&t=710s)) That doesn't mean you have to leave. It means finding out where the fun went. Those two ideas are his; the plan below is mine, built around your limits.

The experiment:

1. List what you did at work recently and mark each item "energises", "fine" or "drains".
2. Pick three directions: one inside your company, one elsewhere in crypto, one outside it.
3. For each, talk to two people who do that work. Ask what a normal week looks like, what bores them, and what they'd need to see from someone like you.
4. For the one that pulls hardest, make a small sample of the work, such as an onboarding plan or a churn analysis, and show it to one of those people. Use only public or made-up data.

You end up with a one-page comparison and one work sample.

Keep going with a direction if you want to do more of the sample after finishing it, and someone offers a next step such as an intro, feedback or a trial task. Change direction if the sample bores you too, or the entry route needs money or time you don't have. If your "drains" are mostly about your manager or company, look at other employers before giving up on the industry.

To back out, just stop. You haven't resigned or spent anything.

...

---

</details>

### Troubleshooting

- Stuck downloading, or `Clone timed out`: run this instead. It only downloads the skill folder.

```bash
npx skills add wousp112/awesome-justin-sun-ideas-to-ai-howto/skills/justin-sun-ideas -g
```

- Still cannot connect, or Git is not installed: use the first way above and paste [AGENT.md](AGENT.md). It has the same content as the skill.
- `Installation cancelled`: `Proceed with installation anyway?` was left on No. Run it again and choose Yes.
- No Node.js: use the first way as well.
- Installed but nothing happens: open a new chat and start with "use the justin-sun-ideas skill".

## Sources

| Interview | Host | Length | What it covers |
| --- | --- | --- | --- |
| [How young people can win in the AI era](https://www.youtube.com/watch?v=0Z-vhBvBmUY) | [Alan Shao @AlanShao111](https://x.com/AlanShao111) | 4 h 22 min | Using AI in daily life, cross-border pricing, free compute, health, freedom |
| [The AI golden age: where should ordinary people bet?](https://www.youtube.com/watch?v=o9Jn__LGGI4) | William Joy (金明) | 47 min | Quantum risk to Bitcoin, US debt, AI applications, health data, his own positions |
| [Beyond the controversy: the best way to evolve](https://www.youtube.com/watch?v=lFnc_92IeEI) | William Joy (金明) | 36 min | Part two of the same interview. Learning from Buffett, Musk and Trump, deciding with Claude, his body-fat plan |
| [Crypto Billionaire Justin Sun: “I Own NOTHING but Crypto!”](https://www.youtube.com/watch?v=Iwz8DRbwtR8) | [Kevin Follonier @KevinWSHPod](https://x.com/KevinWSHPod), When Shift Happens E199 | 75 min, English | The banana, the Buffett lunch, why TRON carries so much USDT, staying 100% in crypto, DeFi security, asking Claude |

The full transcripts show the time on every line, and the contents table at the top links into the video: [Alan Shao](邵艾伦/全文.md), [William Joy part one](金明/全文.md), [part two](金明/下半场全文.md) and [When Shift Happens](Kevin/全文.md). The first three are in Chinese only. The last one keeps the English original next to the Chinese translation.

The Chinese transcripts were made with Gemini and spot-checked against the audio. The When Shift Happens transcript started from YouTube's auto captions and was then checked against the full audio. Quotes from the Chinese interviews are translated, so check the Chinese wording and the video before citing them. The positions he describes are his own. The guides teach you to record and review your own judgments, and they do not tell you what to buy or sell.

## Updates and contributing

Prices and links are rechecked every two weeks, following the [checklist](CHECKLIST.md). Changes are logged in [CHANGELOG](CHANGELOG.md). Both are in Chinese.

Updates and discussion are on the author's X at [@qi9098](https://x.com/qi9098), and in the [wousp AI group](https://x.com/i/chat/group_join/g2060761523975270554/1zZ720v4C2) on X (requires an X account and approval).

To report a wrong quote, timestamp, link or price, open a [correction issue](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/issues/new?template=correction.yml). To suggest a tool, open a [tool issue](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/issues/new?template=tool.yml). Writing rules are in [CONTRIBUTING](CONTRIBUTING.md), in Chinese.

## Sponsors

The book is free to read and has no sponsors yet. This is where a sponsor's name, link and one-line description will go.

> Want to sponsor it? Open a [sponsorship issue](https://github.com/wousp112/awesome-justin-sun-ideas-to-ai-howto/issues/new?template=sponsor.yml) and say who you are and what you'd like to show here. Issues are public, so for anything you'd rather not post in the open, reach the author on X at [@qi9098](https://x.com/qi9098). For now this is only a conversation, and no money is involved.

This slot is the only thing a sponsor gets. Which tools the guides recommend and how the tool table is ordered still depend on how well the tools work. Nothing promotional goes into [AGENT.md](AGENT.md) or the skill.

## License

Everything except the interview transcripts is [CC BY 4.0](LICENSE). The transcripts, and the interview quotes used in the guides, the summaries, AGENT.md and the skill, belong to the original creators. See [NOTICE](NOTICE.md).
