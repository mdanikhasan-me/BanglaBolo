# BanglaBolo MCP Server

A remote [Model Context Protocol](https://modelcontextprotocol.io/) server that exposes BanglaBolo's Bangladesh-focused writing rules to compatible AI clients.

## What it does

The server exposes six task-specific tools and one capability tool:

| Tool | Purpose |
| --- | --- |
| `humanize_bangla` | Prepare instructions for natural Bangladeshi Bangla rewriting |
| `translate_to_bangla` | Prepare translation instructions |
| `rewrite_bangla` | Prepare targeted editing instructions |
| `convert_banglish` | Prepare Banglish reconstruction instructions |
| `check_bangla_quality` | Prepare a qualitative review using explicit criteria |
| `adapt_bangla_tone` | Prepare audience and tone adaptation instructions |
| `banglabolo_capabilities` | Describe the available tools and execution boundary |

**Important:** this server does not contain or call a language model. It returns the relevant BanglaBolo instructions and source text to the connected AI model, which performs the actual writing or review. No OpenAI API key is required. The server does not persist submitted text.

## Free hosting

The project targets Cloudflare Workers. Its stateless Streamable HTTP handler requires no Durable Object, database or paid inference API. Cloudflare's Free plan has usage limits; check the current Cloudflare Workers pricing before deploying.

After deployment, the endpoint is:

`https://banglabolo-mcp.<your-workers-subdomain>.workers.dev/mcp`

The root URL returns a small health response. The MCP endpoint must be opened by an MCP client, not a normal browser tab.

## Local development

Requirements: Node.js 20 or newer and npm.

```sh
cd mcp
npm install
npm test
npm run dev
```

Use an MCP client or MCP Inspector with `http://localhost:8787/mcp`.

## Deploy

1. Create a free Cloudflare account and enable Workers.
2. Install dependencies in this directory: `npm install`.
3. Authenticate Wrangler: `npx wrangler login`.
4. Deploy: `npm run deploy`.
5. Copy the generated `workers.dev/mcp` URL into an MCP client that supports remote Streamable HTTP servers.

For automated GitHub Actions deployment, add repository secrets:

- `CLOUDFLARE_API_TOKEN`: token with permission to edit Workers.
- `CLOUDFLARE_ACCOUNT_ID`: your Cloudflare account ID.

Then run the **Deploy BanglaBolo MCP** workflow manually.

## Privacy and limits

- Submitted text is processed in the request and is not written to a database or log by application code.
- Cloudflare may process operational request metadata under its own service terms.
- There is no account system or per-user authentication in this initial public version. Anyone with the endpoint can call the tools.
- Input is limited to 20,000 characters per tool call.
- Tool output is instruction context, not an independent language-quality guarantee.

## License

MIT. See the repository's root LICENSE file.
