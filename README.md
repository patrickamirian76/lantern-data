# Lantern data

Files that every Lantern downloads from the internet. Each kind of file has its own folder:

| Folder | What it is |
|---|---|
| [`news/`](news/) | The news shown on Lantern's Home page. How to post an item: [news/README.md](news/README.md) |
| [`data/`](data/) | Lists that Lantern uses. `oui.csv` = which company makes which network card, updated by the bot every Sunday. `end-of-life.csv` = end-of-sale and end-of-support dates of Cisco and Meraki devices, also updated by the bot every Sunday. Don't edit them by hand. `last-good.txt` = the last day each of the bot's jobs worked; Lantern doesn't read it |

Every Monday at 8:00 AM (Toronto time) a check on GitHub reads `data/last-good.txt`. If a date is older than Sunday,
the check fails and GitHub sends an email. To run it by hand: **Actions** > **Weekly check of the bot's files** >
**Run workflow**.

This repository is public, so never put anything private here.
