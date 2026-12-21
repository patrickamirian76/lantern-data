# Lantern News

This is where the news shown on every Lantern's Home page comes from.
Each Lantern checks this folder about once an hour (when it has internet)
and shows **5 items**: critical items first, then the newest informative ones.

This repository is public, so never put anything private here.

## What is in this folder

```
index.txt                        the list of items Lantern shows, newest first
2026-12-16-reports-by-email.md   one news item (text)
2026-12-16-reports-by-email.png  its picture (optional)
```

## How to post a news item

1. **Write the text file.** In this folder (`news`), make a new file named
   with today's date and a short name, all small letters, words joined
   with dashes, ending in `.md`. Example: `news/2027-01-15-fortinet-support.md`

2. **Fill it in like this:**

   ```
   title: Fortinet support
   date: 2027-01-15
   picture: 2027-01-15-fortinet-support.png
   tag: informative

   First paragraph of the news.

   Second paragraph. Leave one empty line between paragraphs.
   ```

   - The first 4 lines are always `title:`, `date:`, `picture:` and `tag:`, in that order.
   - `tag:` is `informative` for everything you write. `critical` is used only
     by the lantern-bots program (see "Critical items" below). An item with no
     `tag:` line counts as informative.
   - `date:` is written year-month-day, like `2027-01-15`.
   - Then one empty line, then the text.
   - **Text only.** No bold, no links, no lists: Lantern shows the text
     exactly as typed.
   - No picture? Leave the line as just `picture:` with nothing after it.

3. **Add the picture (optional).** Put it in this same folder with
   the **same name** as the text file, only the ending changes
   (`.png` or `.jpg`). Maximum size **500 KB**. A wide picture
   (like 640 x 360) looks best.

4. **Add the item to `index.txt`** in this folder. Put its file name on the **first
   line** (newest goes on top). One file name per line.

5. **Save it to GitHub** (on github.com: "Commit changes"). Lanterns pick
   it up within about an hour.

## Critical items

Critical items are Cisco and Meraki advisories that Cisco scores 10 out of 10.
They are **not written by hand**. The lantern-bots program on Patrick's own
server adds them here by itself, keeps them at the top of `index.txt`, and
removes them 7 days after posting. There are never more than 5 of them.
Lantern shows them first with a red icon. They can take all 5 places, and the
newest informative items fill whatever places are left.

Informative items (blue icon) are never removed, so this repo keeps the history
of Lantern.

## How to remove a news item

Delete its line from `index.txt` and save. Lanterns stop showing it
within about an hour. The item's own files can stay; only what is listed
in `index.txt` is shown.

## Good to know

- Lantern reads `index.txt` from the top until it has found 5 informative
  items. Older items further down are simply not shown.
