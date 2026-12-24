# Website Checks: a public MCP server

Nine live checks of any public website or domain, for **Claude, ChatGPT, Cursor or any MCP client**. Ask "why doesn't my site open?" and the assistant looks instead of guessing: DNS, the server, the certificate, the page.

- **Server address:** `https://panel.arabyhost.com/mcp/website-checks` (Streamable HTTP)
- **Sign-in:** none. No account and no key
- **Read only:** it reads what the site already shows any visitor. It logs in nowhere, sends no forms and does not look for security holes
- **Registry name:** `com.arabyhost/website-checks` in the [official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=com.arabyhost)
- **Guide:** [Check any website from Claude or ChatGPT](https://arabyhost.com/en/guides/check-website-with-ai/) · [بالعربي](https://arabyhost.com/guides/check-website-with-ai/)

Each problem comes back as a short code with its meaning and what to do, so the model does not have to interpret raw headers. The same checks are [web pages on arabyhost.com](https://arabyhost.com/en/tools/), and answers link to them.

## Tools

| Tool | What it answers | Input |
|---|---|---|
| `check_uptime` | Is the site down for everyone, and why: DNS, the server's ports, HTTPS, or an error page (WordPress database error, suspended account, maintenance mode, Cloudflare 52x) | `site` |
| `check_ssl` | Do browsers trust the certificate, and if not why? Days left, issuer, names covered, chain, protocol | `site` |
| `check_dns` | A record's current value at the domain's own nameserver, and which of 15 public resolvers already see it | `site`, `type` (optional: `A`, `AAAA`, `CNAME`, `MX`, `NS`, `TXT`) |
| `check_headers` | Every redirect to the final page with its status and time, and the security headers graded A to F | `site` |
| `check_domain` | Registration date and age, expiry, registrar, nameservers, status, DNSSEC (from RDAP) | `site` |
| `check_hosting` | Who hosts the site, the CDN in front of it, who runs its DNS and email, what it is built with | `site` |
| `check_email_records` | MX, SPF with the DNS lookups it costs, DKIM keys and DMARC, with what is wrong in each | `site`, `dkim_selector` (optional) |
| `check_page_seo` | On-page SEO of one page out of 100: title, description, headings, canonical, noindex, sharing tags, alt text, structured data | `site` |
| `check_ai_readiness` | Can ChatGPT, Claude and Perplexity read the site? Which AI crawlers robots.txt blocks, text without JavaScript, structured data, llms.txt | `site` |

## Connect

### Claude Code

As a plugin, with a skill that knows which check to run first:

```
/plugin marketplace add arabyhost/website-checks-mcp
/plugin install website-checks@arabyhost-checks
```

Or the server alone:

```bash
claude mcp add --transport http website-checks https://panel.arabyhost.com/mcp/website-checks
```

### Claude and ChatGPT

Add a custom connector with the address `https://panel.arabyhost.com/mcp/website-checks` and choose no authentication.

### Codex

```bash
codex mcp add website-checks --url https://panel.arabyhost.com/mcp/website-checks
```

### Gemini CLI

```bash
gemini extensions install https://github.com/arabyhost/website-checks-mcp
```

### Cursor

Put [examples/cursor-mcp.json](examples/cursor-mcp.json) in `~/.cursor/mcp.json`.

### VS Code

Put [examples/vscode-mcp.json](examples/vscode-mcp.json) in `.vscode/mcp.json`.

## Try it

- "My site example.com doesn't open. Is it down for everyone?"
- "I changed my nameservers an hour ago. Who still sees the old address?"
- "Our invoices land in spam. Check our domain's records and write the ones I should add."
- "Check the certificate and the expiry date of these five domains, and list what ends this month."

Or call it directly:

```bash
curl -s https://panel.arabyhost.com/mcp/website-checks \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"check_ssl","arguments":{"site":"expired.badssl.com"}}}'
```

A Python example with no dependencies is in [examples/check.py](examples/check.py).

## Good to know

- The checks run from a server in Germany. A site that blocks foreign visitors may look down when it is not.
- Results are kept for a while so the checked site is not asked again and again: a minute for uptime, two for DNS, an hour for SSL, a day for AI readiness. `checked_at` says when.
- Private and internal addresses are refused.
- Checks are limited per address, per minute and per day. For watching a site around the clock, use a monitoring service.

## What it sends

A call carries the site to check, and the record type or DKIM selector when given. It does not send your conversation or your files, and it needs no account. How ArabyHost handles data: [privacy policy](https://arabyhost.com/en/legal/privacy/).

## About ArabyHost

Arabic-first [web hosting](https://arabyhost.com/en/web-hosting/) and domains for Egypt and the Arab world. To let an assistant fix things on your own hosting and not only check them, see [arabyhost-mcp](https://github.com/arabyhost/arabyhost-mcp). For finding a domain name, see [arabyhost-domains-mcp](https://github.com/arabyhost/arabyhost-domains-mcp).

---

## بالعربي

خادم MCP عام من **عربي هوست**، من غير حساب ولا مفتاح. تكتب للمساعد «موقعي مش بيفتح» فيفحص الموقع نفسه: هل هو واقع عند كل الناس، والشهادة، وDNS، وتاريخ انتهاء الدومين، وسجلات البريد SPF وDKIM وDMARC، وسيو الصفحة، وهل تقدر برامج الذكاء الاصطناعي تقراه.

- العنوان: `https://panel.arabyhost.com/mcp/website-checks`
- في Claude Code:

```bash
claude mcp add --transport http website-checks https://panel.arabyhost.com/mcp/website-checks
```

- الشرح كامل: [افحص أي موقع من Claude أو ChatGPT](https://arabyhost.com/guides/check-website-with-ai/)

## Licence

MIT
