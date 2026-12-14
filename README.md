# Starrigan Games

The public site for Starrigan Games, at https://starrigangames.github.io.

- The front page is the studio's own page: `index.html`, `studio.css`, `404.html`, `fonts/` and `images/`. It is kept by hand here.
- The picture on the GHOST TRACK card is a loop of short clips from the weekly reels, `images/ghost-track-reel.mp4`, laid over the still picture beside it. `tools/make_reel.py` makes that file: its top lines say how to run it, and its list of pieces says which clips play and in what order. A visitor whose device asks for less motion or to save data sees the still picture with a play button, and the clips are only fetched if they press it.
- `ghost-track/` holds the pages for GHOST TRACK. They are built by a script from the words in `ghost-track-words/` and the game's own notes, so please don't edit them here.
- `ghost-track-words/` holds every word on GHOST TRACK's pages. Change them there: its README says which file holds what.
- `game.html`, `road-map.html` and `watch-log.html` send old links on to the same pages in `ghost-track/`.
