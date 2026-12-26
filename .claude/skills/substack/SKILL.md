---
name: substack
description: Draft, edit and format Substack posts from Claude Code, then hand the user a draft to publish. Use when the user wants to turn notes or a Markdown file into a Substack post, add an image, update a draft, get a post ready to publish, or check post stats.
---

# Substack

Work through the `mcp__substack__*` tools. They act on the user's real, signed-in account.

## Rules

1. **Draft first, and let the user publish.** The normal finish is a saved draft that the user reviews and publishes on Substack. Never call `publish_post` or `schedule_post` until the user has seen the draft and clearly approved that post. "Write a post" is not approval to publish.
2. **State the reach before publishing.** Say the title, the audience, whether it will be emailed and to how many subscribers. A sent email cannot be recalled, and `publish_post` emails by default. Pass `send_email` explicitly.
3. **Never ask for the login cookie in chat, and never print, log or commit it.** If the user pastes it, tell them to sign out of Substack and back in to cancel it, then connect again in their own terminal.
4. **Do not invent facts.** Check claims, figures, dates and links against sources. Tell the user what you could not confirm.
5. No bulk Notes, automatic replies or mass messages.

## Workflow

1. **Check the connection.** Call `list_posts` with a small limit. If it fails, see Problems.
2. **Prepare the text.** Save it as `posts/<slug>.md`. Fix spelling, structure and headings while keeping the user's voice. List any change of meaning.
3. **Check the formatting.** Supported: headings, paragraphs, bullet and numbered lists, quotes, code blocks, rules, images by public URL, bold, italic, strikethrough, inline code, links. Tables and checkboxes do not convert, so turn them into lists.
4. **Add images.** Images need a public URL. For a local file, tell the user that uploading makes it publicly reachable, then run:
   `uv run .claude/skills/substack/scripts/upload_image.py "path/to/image.png"`
   Put the printed URL in the Markdown: `![Description](URL)`.
5. **Create the draft.** Call `create_draft` with `title`, `subtitle`, `body_markdown` and `audience`. Leave the title and subtitle out of the body.
6. **Read it back.** Call `get_post`. Confirm the title, headings, links, image and ending all arrived. Give the user the edit link and ask them to review it.
7. **Hand over for publishing.** Ask the user to open the draft, check the audience and email setting, and press Publish. Use `publish_post` or `schedule_post` only if the user asks you to do it and approves that post. Warn them it is experimental, because Substack may refuse. Read the draft again first, in case it changed.
8. **Verify.** Once the user says it is published, or after a publish call, call `list_posts`, confirm the status is `published`, and give the user the live URL.

## Problems

- **Edits disappear.** An open Substack editor tab or app can autosave its older copy over yours. Ask the user to close it, then update the draft again. If it keeps happening, offer a fresh draft.
- **`auth_expired`.** Substack can ask for another sign-in before publishing even when saving drafts works, and signing in again may not clear it. This is a security check: do not retry repeatedly or try to work around it. Say plainly that the post is not live, and ask the user to open the draft and press Publish. If reading fails too, they need to connect again: run `uvx substack-api-mcp@1.0.7 connect --token` in their own terminal with nothing after it, then paste the cookie once when asked.
- **Publishing seems to fail.** Check `list_posts` before retrying, so nothing is sent twice.
- **Rate limited.** Wait a few minutes. Do not retry in a loop.
- **Tools missing.** Ask the user to restart Claude Code in this folder and approve the `substack` server.
