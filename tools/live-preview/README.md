# Live preview server (optional)

Not part of any skill, and no skill starts it. The UX review page already updates by itself when you open it as a file. Use this server only if you want a `localhost` link, for example for the `twibbit.live-preview` Buzz plugin.

`serve-live.py` serves one folder on your computer only and reloads the page about a second after any file in that folder changes. Use it to watch a UX review update while an agent edits it.

```
python3 tools/live-preview/serve-live.py /path/to/folder 8080
```

Open `http://localhost:8080/your-page.html`. Stop it with Ctrl+C.

- Listens on `127.0.0.1` only, so other computers cannot reach it.
- Answers only requests addressed to `localhost` or `127.0.0.1` on that port, and refuses requests sent by other websites. A web page open in your browser cannot read your files through it.
- Serves only pages and images (`.html`, `.htm`, `.css`, `.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`, `.svg`) inside the folder you name. It does not serve `TWIBBIT.md`, other notes, hidden files or folder listings, and nothing outside the folder, also not through a link.
- Adds a small refresh script to HTML pages as they are served. Your files on disk are not changed.
- When the page reloads it starts over, for example a tab selection goes back to the first tab.

Needs Python 3. No other tools. Not tested on Windows or Linux.
