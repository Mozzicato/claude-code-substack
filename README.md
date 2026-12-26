# Claude Code + Substack

**Turn rough notes into a formatted Substack draft by talking to Claude Code. You review it and press Publish.**

## Quick start

You need [Claude Code](https://claude.com/claude-code), [uv](https://docs.astral.sh/uv/getting-started/installation/) and a Substack publication.

**1. Get the repo**

```bash
git clone https://github.com/Mozzicato/claude-code-substack.git
cd claude-code-substack
```

**2. Connect your Substack**

```bash
uvx substack-api-mcp@1.0.7 connect --token
```

Run it exactly as shown. When it asks, paste your `substack.sid` cookie ([where to find it](#find-your-substack-cookie)) and press Enter. It works like a password, so paste it only in your own terminal, never in a chat.

**3. Open Claude Code and ask**

```bash
claude
```

Approve the `substack` server, then say: *"Turn posts/example.md into a Substack draft. Don't publish it."*

**4. Review and publish**

Open the draft on your computer or phone, check it and press **Publish**. Nothing reaches your readers until you do.

The skill itself is one file: [SKILL.md](.claude/skills/substack/SKILL.md).

## What it does

- Edits and formats your article while keeping your voice
- Uploads your images and saves a private draft
- Gives you the link to review and publish
- Reads your post stats

I used this workflow to prepare [my guide to the 16VC Founder Grants](https://salaudeen.substack.com/p/beyond-the-10k-a-founders-guide-to). Claude edited it and saved the draft, then I pressed Publish.

**Can Claude press Publish too?** Treat that as experimental. The connector has a publish tool, but Substack asked for another sign-in both times I tried it, even straight after I had signed in again. Saving drafts worked.

**Know the risks.** This uses [substack-api-mcp](https://github.com/cotletdev/substack-api-mcp-server), an unofficial connector that works through your own login. Neither it nor this repo is made by Substack. It could stop working if Substack changes something, and you are responsible for following Substack's terms.

## Find your Substack cookie

1. Sign in to Substack in Chrome.
2. Press `F12` and open **Application > Cookies > https://substack.com**.
3. Copy the value of `substack.sid`.
4. Run the connect command from step 2 with nothing after it. Wait for `auth_token cookie value (input hidden):`, then paste once and press Enter. Nothing appears as you paste.
5. Run `uvx substack-api-mcp@1.0.7 status`. It should show your name.

> ### Protect that cookie
> It works like a password: anyone who has it can use your Substack account.
> - Never paste it into Claude or any other chat.
> - Never commit it to GitHub.
> - The connector saves it as plain text in `.config/substack-api-mcp/session.json` in your user folder. Don't connect on a shared computer.
> - If it leaks, sign out of Substack and back in, then connect again.

## More things to ask

- "Edit this article, add cover.png at the top and save it as a draft."
- "Check my draft for spelling, broken links and claims I should verify."
- "How did my last post do?"

Your files in `posts/` are ignored by Git, so drafts don't end up in your public fork.

## If something goes wrong

| Problem | Fix |
|---|---|
| Substack asks you to sign in again when publishing | Open the draft and press Publish yourself. Signing in again didn't fix this for me |
| `unrecognized arguments` when connecting | Don't put the cookie on the command line. Run the command, then paste when asked |
| "Substack did not confirm the session" | Copy the whole cookie again, run the command and paste it only once |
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
