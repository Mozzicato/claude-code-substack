# Claude Code + Substack

Write, edit, format and publish Substack posts by talking to Claude Code.

This repo contains a Claude Code skill and a ready-made setup. Give Claude your notes or a rough draft. It cleans up the text, adds your image and saves a private draft for you to review. It is told to publish only after you approve.

I used this workflow to prepare [my guide to the 16VC Founder Grants](https://salaudeen.substack.com/p/beyond-the-10k-a-founders-guide-to). Substack asked for a fresh sign-in at the last step, so I pressed Publish myself. That can happen to you too, and the fix is below.

## Before you start

You need:

- [Claude Code](https://claude.com/claude-code)
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which runs the Substack connector
- A Substack publication you can publish to

**Know the risks.** This uses [substack-api-mcp](https://github.com/cotletdev/substack-api-mcp-server), an unofficial connector that works through your own login. Neither it nor this repo is made by Substack. It could stop working if Substack changes something, and you are responsible for following Substack's terms.

## Set up

**1. Get the repo**

Clone it directly, or fork it first and clone your fork:

```bash
git clone https://github.com/Mozzicato/claude-code-substack.git
cd claude-code-substack
```

**2. Copy your Substack login cookie**

Sign in to Substack in Chrome. Press `F12`, open **Application > Cookies > https://substack.com**, and copy the value of `substack.sid`.

**3. Connect**

Run this in your own terminal and paste the value when asked. The prompt calls it `auth_token`, and nothing appears as you paste:

```bash
uvx substack-api-mcp@1.0.7 connect --token
uvx substack-api-mcp@1.0.7 status
```

The second command should show your name.

**4. Open Claude Code in this folder**

```bash
claude
```

Approve the `substack` server when asked.

> ### Protect that cookie
> It works like a password: anyone who has it can use your Substack account.
> - Never paste it into Claude or any other chat.
> - Never commit it to GitHub.
> - The connector saves it as plain text in `.config/substack-api-mcp/session.json` in your user folder. Don't connect on a shared computer.
> - If it leaks, sign out of Substack and back in, then connect again.

## Use it

Try asking:

- "Turn posts/example.md into a Substack draft. Don't publish it."
- "Edit this article, add cover.png at the top and save it as a draft."
- "Publish that draft and email it to everyone."
- "How did my last post do?"

Your files in `posts/` are ignored by Git, so drafts don't end up in your public fork.

## If something goes wrong

| Problem | Fix |
|---|---|
| Substack asks you to sign in again | Open the draft and press Publish yourself, or sign out and in, then repeat steps 2 and 3 |
| Claude's edits disappear | Close the draft in every Substack tab and app, then ask Claude to update it again |
| Tables look wrong | Substack drafts made this way don't support tables, so ask for a list |
| Claude can't see the Substack tools | Restart Claude Code in this folder and approve the server |
| Text errors on Windows | Run `$env:PYTHONUTF8=1` in PowerShell first |

## What's inside

- `.claude/skills/substack/SKILL.md`: the instructions Claude follows
- `.claude/skills/substack/scripts/upload_image.py`: uploads a local image to Substack
- `.claude/settings.json`: tells Claude Code to ask before any tool that changes your account
- `.mcp.json`: starts the connector, pinned to version 1.0.7

## Credits

Built by [Salaudeen Mubarak](https://salaudeen.substack.com), who writes HYSTERICAL CODERS. If this saved you time, star the repo and subscribe.

The connector is made by Cotlet and has its own licence (Elastic License 2.0). It is downloaded separately and not included here. The files in this repo are under the [MIT License](LICENSE).
