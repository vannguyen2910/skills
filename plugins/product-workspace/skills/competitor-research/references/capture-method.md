# Capture method

Headless Chrome from Bash. Save to the session scratchpad first, view the image, then copy the keeper into `work/competitors/`.

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --hide-scrollbars \
  --window-size=1440,900 --virtual-time-budget=15000 \
  --screenshot=<scratchpad>/shots/<name>.png "<url>"
```

- Long pages: raise the height (1800, 2600, 3600) so the whole page is in one image. Check the bottom; install-app and cookie pop-ups can cover it.
- macOS has no `timeout`. If a page hangs, kill the Chrome process and record the page as not captured.
- Look at every image with the Read tool before keeping it.
- Mobile layouts are not captured here; real phone screens are the owner's.

## File names
`NN-feature-product-platform.png`, NN = checklist row (two digits), platform `web` or `app`. Examples: `03-search-adplist-web.png`, `11-mentor-signup-codementor-web.png`. One more shot of the same screen: add `-2`.

## Not captured (record, do not work around)
Blank "email us" pages, 403/404, hangs, login walls, CAPTCHAs. Write the URL, what happened and `unknown` in the log. Do not retry with other user agents or tricks.

## Library and phone screens
- Library screens (Mobbin and similar) are other companies' images: internal evidence only. Log the library's link for the screen, the date, `By` = `AI via <library>` and the app version as `unknown` unless the image shows it. Library images show the app as of the day it was captured, never write "currently".
- Download the image at once (library links expire); view it before keeping it; keep only screens that show what the checklist row asks.
- If the library says a paid plan or login is needed, write it under "Not captured, and why" and ask the owner; do not use another route.
- Phone screens captured by the owner: file name ends `-app`, owner removes email, card and meeting links first.
- Products outside the checklist (for example ones only in `evidence.md`) get a column and a folder only after the owner confirms the list.
