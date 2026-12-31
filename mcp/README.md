# Bangla Humanizer MCP Server

A remote [Model Context Protocol](https://modelcontextprotocol.io/) server that exposes Bangla Humanizer's Bangladeshi Bengali writing rules to compatible AI clients.

## What it does

The server exposes six task tools and one capability tool:

| Tool | Purpose |
| --- | --- |
| `humanize_bangla` | Prepare instructions for natural Bangladeshi Bangla rewriting |
| `translate_to_bangla` | Prepare translation instructions |
| `rewrite_bangla` | Prepare targeted editing instructions |
| `convert_banglish` | Prepare Banglish reconstruction instructions |
| `check_bangla_quality` | Prepare a qualitative review using explicit criteria |
| `adapt_bangla_tone` | Prepare audience and tone adaptation instructions |
| `bangla_humanizer_capabilities` | Describe the available tools and execution boundary |

**Important:** this server does not call a language model API. It returns the Bangla Humanizer instructions and source text to the connected AI model, which writes or reviews the text. No OpenAI or Anthropic API key is needed, and the server does not store submitted text.

## Free hosting

The server runs on Cloudflare Workers using a stateless Streamable HTTP handler with no database or paid inference API. Check Cloudflare's current Workers free plan limits before deploying.

After deployment, the endpoint is:

`https://bangla-humanizer-mcp.<your-workers-subdomain>.workers.dev/mcp`

The root URL returns a small JSON health response. Open the `/mcp` endpoint from an MCP client, not a normal browser tab.

## Local development

Requires Node.js 20 or newer and npm.

```sh
cd mcp
npm install
npm test
npm run dev
```

Connect an MCP client or MCP Inspector to `http://localhost:8787/mcp`.

## Deploy

1. Create a free Cloudflare account and enable Workers.
2. Run `npm install` inside `mcp/`.
3. Authenticate Wrangler with `npx wrangler login`.
4. Deploy with `npm run deploy`.
5. Add the generated `workers.dev/mcp` URL to your MCP client.

For GitHub Actions deployment, add these repository secrets:

- `CLOUDFLARE_API_TOKEN`: token with permission to edit Workers.
- `CLOUDFLARE_ACCOUNT_ID`: your Cloudflare account ID.

Then trigger the **Deploy Bangla Humanizer MCP** workflow manually.

## Privacy and limits

- Submitted text is handled in memory during the request and is not logged or saved by application code.
- Cloudflare may process normal request metadata under its own service terms.
- This initial public version has no per-user login. Anyone with the endpoint URL can call the tools.
- Input is capped at 20,000 characters per tool call.
- Tool output provides writing guidance, not an independent naturalness score.

## License

MIT. See the repository root LICENSE file.
