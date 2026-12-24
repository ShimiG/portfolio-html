# Button

Large, plainly labelled buttons, at least 3rem (54px) tall, with a 2px border and `radius-control`.

- **Primary** (`button.primary`): full width, 1.25rem bold, `accent` fill with a `page` label. There is one: **Check this page** (then **Check again**). While it works it is disabled (60% opacity) and reads **Checking the page…**.
- **Default** (`button`): `page` fill, `text` label, `line` border. Set up the picture check, Read the result aloud, Save a report for the developer, Try again.
- **Toggle** (`button[aria-pressed]`): a default button that fills with `accent` while on, like the primary. **Larger text** and **Quiet checks while I browse**. The state is in `aria-pressed`, and the label never changes, so the setting is named the same either way.
- **Watch** (`button.watch`): bold, on a video's card: **Check this video while it plays**.

Focus is a 4px `focus` outline 3px out. Labels say what happens, in sentence case, with no icon. Static rendition of `apps/extension/src/sidepanel/render.ts` @ 99108f6.
