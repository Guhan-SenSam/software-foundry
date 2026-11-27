# Serving pages to the user

The user may be watching the run from another machine. A page opened in a browser tab on the build machine reaches them only as a stream of that machine's screen, which is slow and unreliable. So every page the run makes for the user is served over Tailscale, and the user opens it in their own browser.

This covers everything the user is meant to look at in a browser:

- the debate board;
- diagrams and the visual options from phase 2;
- evidence contact sheets and review pages;
- the product itself, when it is a website or has a web front end: the dev server during the build and the preview for the user's five-minute check.

## Run pages

Keep the run's pages under one folder, `docs/workflow/`, and serve it once, in preflight:

```bash
scripts/serve_pages.sh start docs/workflow        # prints http://<machine>.<tailnet>.ts.net:8765/
```

The script listens only on this machine's Tailscale address. Record the URL in `foundry.config.md`. From then on, when you tell the user about a page, give its URL under that address, for example `http://<machine>.<tailnet>.ts.net:8765/debate-board.html`, and not a file path. You may also open it in a tab on the build machine, but the URL is what you hand over.

Stop the server in phase 9 with `scripts/serve_pages.sh stop`, and say in the report that you did.

## The product, when it is a website

- Start dev and preview servers bound to the Tailscale address (`tailscale ip -4`), on a port of their own. Most tools take `--host <address>`. Put the exact command in `AGENTS.md` so every agent starts it the same way.
- Some frameworks refuse requests whose host name they do not know. Add the machine's tailnet name to the framework's allowed hosts.
- The five-minute check in phase 6 and the checklist in phase 9 give the user tailnet URLs.
- A tailnet URL is plain HTTP. Tailscale encrypts the traffic, but the browser does not treat the page as secure, so features that need a secure context (service workers, camera, clipboard, some sign-in flows) will not work on it. For those, use `tailscale serve --bg <port>`, which gives an HTTPS address on the tailnet. It has to be enabled once for the tailnet by the user; if the command prints a link to enable it, pass the link to the user and wait.

## Limits

- **Tailnet only.** Never bind a server to `0.0.0.0` or a public interface, and never use `tailscale funnel`, which publishes to the internet. Do either only if the user asks for it in so many words.
- **Nothing private in the served folder.** Everything under the folder can be read by every device on the tailnet. Keep secrets, tokens and `.env` files out of it, and do not serve the repository root.
- **Agents test against it too.** The address the user opens is the address evidence is captured from, so a page that works for the agent works for the user.

## Without Tailscale

If `tailscale` is missing or not connected, say so in preflight and ask the user how they want to see pages. Until they answer, fall back to local files opened on the build machine, and tell the user that is what they are getting.
