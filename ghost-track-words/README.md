# GHOST TRACK's words

These files hold every word a visitor reads on GHOST TRACK's pages, which sit in the `ghost-track` folder beside this one. The game's site builder, kept with the game, turns them into those pages, together with how far along each piece of the game is. So edit the words here, never the pages.

Everything in this folder is public, comments included. The builder stops, and writes nothing, if any of these files holds what is only for us: a decision ID, a ticket or card number, a path in the game's files, a name from the game's world that `names.txt` doesn't approve, or a file in `pictures/` named for one.

## Which file holds what

| File | What is in it | Who changes it |
| :--- | :--- | :--- |
| `site.toml` | The front page's opening (your words), the setting lines under it (each one approved by you, line by line), the status line, the feedback box, "How it's made", and the settings: the site's address, the channel's address, your Reddit profile address and the feedback form's link. The reel's end card prints four of these, the site's address, the studio's name, the line above the title (`eyebrow`) and your Reddit profile address, and one sentence of the opening. The card keeps its own copy of the four with the game, and the builder stops while the two differ, so a change to one of them is made in both places and the card is drawn again. The rest of the opening can change here alone, as long as it keeps that sentence | You, when a link is ready |
| `game.toml` | The game page's seven chapters: each one's title, intro and term cards, and the page's own setting lines (each one approved by you, line by line). Also what the front page says about chapters 1 to 4 | You, or the weekly run when a term is added |
| `road-map.toml` | The milestone cards, the "not designed yet" line for each group, the date the road map was counted and the last change | The weekly run |
| `watch-log.toml` | One entry for each reel: date, length, title, a short line, the music credit, the named changes, and the video's YouTube id once it is uploaded. With the uploads list set in `site.toml`, the front page plays the channel's newest upload as soon as any reel has an id, and so does the watch log's newest entry until its own id is in. So a new reel shows on both pages the moment you upload it | The weekly run drafts it, you merge it |
| `names.txt` | The names from the game's world the site may print. Anything else from that world (a ship, a Captain, the flagship) stops the build | You |
| `pictures/` | Pictures for the shot slots, taken from the reels. A slot with no picture shows a plain panel | You approve each one |

Nothing about how built a piece is typed by hand. A term card names a piece on the game's road map (`piece = "..."`), and its mark follows that piece: filled when built, half filled when milestone 2 builds it, empty when designed and waiting. A term with no piece on the road map says its own `state` instead (`idea`, for example). A card that has a `glossary = "..."` takes its first words from the game's own console line for that word, so the site and the game agree.

Approving a name with a rank or a title, such as `Chief Sall`, lets the name through without it too.

## Each week

The weekly run changes these files and rebuilds the pages in one pull request on this repo:

1. Adds the new reel's entry to the top of `watch-log.toml`, with no video id yet, and fills in the ids of earlier reels it finds on the channel.
2. Rewrites `counted_on` and `last_change` in `road-map.toml`.
3. Checks the few lines that state progress in words, because no count feeds them: the front page's status line, the intros of chapters 6 and 7, and the milestone cards.
4. Rebuilds the pages in `ghost-track/` from them.

Merge it after you post the reel. Merging puts the pages live within a few minutes.
