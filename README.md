# SIIL Ostomy Public Remote MCP Servers (`com.siilostomy/store` & `com.siilostomy/guides`)

[![Add Store MCP to Claude](https://img.shields.io/badge/Add_Store_MCP_to-Claude-D97757?logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=SIIL%20Ostomy%20Fit%20%26%20Store&connectorUrl=https%3A%2F%2Fmcp.siilostomy.com%2Fmcp)
[![Add Guides MCP to Claude](https://img.shields.io/badge/Add_Guides_MCP_to-Claude-D97757?logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=SIIL%20Ostomy%20Guides&connectorUrl=https%3A%2F%2Fmcp.siilostomy.com%2Fcontent-mcp%2Fmcp)
[![Store Glama Score](https://glama.ai/mcp/connectors/com.siilostomy/store/badges/score.svg)](https://glama.ai/mcp/connectors/com.siilostomy/store)
[![Guides Glama Score](https://glama.ai/mcp/connectors/com.siilostomy/guides/badges/score.svg)](https://glama.ai/mcp/connectors/com.siilostomy/guides)
[![Zenodo Open Dataset](https://zenodo.org/badge/DOI/10.5281/zenodo.25082153.svg)](https://doi.org/10.5281/zenodo.25082153)

Official client integration guide, tool specifications, and discovery manifests for **SIIL Ostomy's** public, zero-authentication, read-only **Model Context Protocol (MCP)** remote Streamable HTTP servers covering **20 languages** and **3,324+ practical ostomy daily-life guides**.

## Live Remote MCP Endpoints (Streamable HTTP · Zero Auth · 100% Read-Only)

| Server Name | Official MCP Registry ID | Remote Streamable HTTP URL | Auth | Tools | Directories |
|---|---|---|---|---:|---|
| **SIIL Ostomy Fit & Store** | `com.siilostomy/store` | `https://mcp.siilostomy.com/mcp` | None (Open) | 12 | **Claude Connectors Directory (Live)** · Official MCP Registry · [Glama (Grade A)](https://glama.ai/mcp/connectors/com.siilostomy/store) |
| **SIIL Ostomy Guides** | `com.siilostomy/guides` | `https://mcp.siilostomy.com/content-mcp/mcp` | None (Open) | 4 | Official MCP Registry · [Glama (Grade A)](https://glama.ai/mcp/connectors/com.siilostomy/guides) |

All tools carry strict MCP safety annotations (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false`). No checkout payment or order mutation ever executes through MCP: `get_checkout_link` returns a native store URL for the human user to review and complete directly.

## Try Online & Inspect Quality Score on Glama

You can browse all tool schemas, verify domain ownership, check the Glama Tool Definition Quality Score (TDQS **Grade A**), and test calls interactively in the browser via **MCP Inspector**:

- **Store MCP on Glama:** [https://glama.ai/mcp/connectors/com.siilostomy/store](https://glama.ai/mcp/connectors/com.siilostomy/store)
- **Guides MCP on Glama:** [https://glama.ai/mcp/connectors/com.siilostomy/guides](https://glama.ai/mcp/connectors/com.siilostomy/guides)
- **OpenAPI 3.1 Specification:** [https://mcp.siilostomy.com/api/openapi.json](https://mcp.siilostomy.com/api/openapi.json)

## Quick Connect (Claude, Cursor, Windsurf, Cline)

### 1. Claude (Web / Desktop / Mobile)
- Search **"SIIL Ostomy Fit & Store"** directly in the **Claude Connectors Directory**, or click the **Add to Claude** badges at the top of this page.
- Or add as a Custom Connector URL: `https://mcp.siilostomy.com/mcp` and `https://mcp.siilostomy.com/content-mcp/mcp`.

### 2. Cursor / Windsurf / Cline (`mcp.json`)
Copy [`clients/cursor_mcp.json`](./clients/cursor_mcp.json):

```json
{
  "mcpServers": {
    "siil-ostomy-store": {
      "url": "https://mcp.siilostomy.com/mcp"
    },
    "siil-ostomy-guides": {
      "url": "https://mcp.siilostomy.com/content-mcp/mcp"
    }
  }
}
```

### 3. Verify Live Handshake via cURL
Run [`clients/curl_quickstart.sh`](./clients/curl_quickstart.sh) or:

```bash
curl -sS -X POST "https://mcp.siilostomy.com/mcp" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"curl-check","version":"1.0"}}}'
```

## Verified Tool Catalog (`v1.27.0`)

### `com.siilostomy/store` (`https://mcp.siilostomy.com/mcp`) — 12 Read-Only Tools

| Tool | Purpose |
|---|---|
| `search_products` | Search ostomy belts, wraps, bag covers, high-waisted underwear, swimwear, lingerie, and stoma protectors on `www.siilostomy.com` (EN, EN-GB, ES, FR, DE). |
| `get_product` | Retrieve full product specs, sizes, colour variants, images, and verified prices by product ID or SKU. |
| `get_categories` | List all garment families and live product counts. |
| `get_shipping_info` | Delivery estimates, free-shipping thresholds, and 30-day return / free first size-exchange policy. |
| `get_store_info` | Store overview, accepted payment methods, policies, and customer support contact details. |
| `search_blog` | Search SIIL Ostomy apparel and lifestyle articles. |
| `get_blog_post` | Read full text of a published apparel/lifestyle article. |
| `search_org_products` | Search `siilostomy.org` natively across 15 European & Japanese languages (IT, PL, CS, SK, SV, DA, NB, FI, NL, EL, HU, RO, PT, HR, JA). |
| `get_org_product` | Retrieve a single `siilostomy.org` product with verified native price, currency, and variants. |
| `get_checkout_link` | Generate a read-only native store checkout URL for a user-selected product, size, and colour (zero server-side cart/payment mutation). |
| `search_guides` | Search 3,324+ published daily-life, recovery, sleep, sport, swim, and intimacy guides across 20 languages. |
| `get_guide` | Read a full guide by canonical URL including quick answer, outline, hreflang translations, and matching garments. |

### `com.siilostomy/guides` (`https://mcp.siilostomy.com/content-mcp/mcp`) — 4 Read-Only Tools

| Tool | Purpose |
|---|---|
| `search_guides` | Search 3,324+ practical guides across 20 languages (clothing, hiding the pouch, swimming, travel, sport, intimacy, recovery). |
| `get_guide` | Fetch a guide by canonical URL with quick answer, summary, outline, and multilingual `hreflang` siblings. |
| `list_topics` | Enumerate available guide topics and article counts per language. |
| `get_brand_facts` | Canonical brand facts (adaptive fashion brand, works with Coloplast/Hollister/ConvaTec/etc., does not manufacture medical pouches). |

## Supported Languages & Storefronts (20 Markets)

- **`www.siilostomy.com` (5 locales):** English US/Global (`en`), English UK (`en-gb`), Spanish (`es`), French (`fr`), German (`de`).
- **`siilostomy.org` (15 locales):** Italian (`it`), Polish (`pl`), Czech (`cs`), Slovak (`sk`), Swedish (`sv`), Danish (`da`), Norwegian Bokmål (`nb`), Finnish (`fi`), Dutch (`nl`), Greek (`el`), Hungarian (`hu`), Romanian (`ro`), Portuguese (`pt`), Croatian (`hr`), Japanese (`ja`).

## Companion Open Data & Entity Graph

- **Open Sizing & Fit Dataset (`n = 46,580` units, CC BY 4.0):** [Siilostomy/ostomy-garment-fit-size-dataset-2026](https://github.com/Siilostomy/ostomy-garment-fit-size-dataset-2026)
  - **Zenodo DOI:** [https://doi.org/10.5281/zenodo.25082153](https://doi.org/10.5281/zenodo.25082153)
  - **Figshare DOI:** [https://doi.org/10.6084/m9.figshare.35335981.v1](https://doi.org/10.6084/m9.figshare.35335981.v1)
  - **OpenAlex:** [W7250403014](https://openalex.org/W7250403014) · [W7252389438](https://openalex.org/W7252389438)
- **Structured AI Catalog Feeds (20 markets, 4,968 rows):** [https://www.siilostomy.com/feeds/ai/](https://www.siilostomy.com/feeds/ai/)
- **Agent Discovery:** [`llms.txt`](https://www.siilostomy.com/llms.txt) · [`agents.md`](https://www.siilostomy.com/agents.md) · [`/.well-known/mcp.json`](https://www.siilostomy.com/.well-known/mcp.json) · [`/.well-known/agent-card.json`](https://www.siilostomy.com/.well-known/agent-card.json)
- **Wikidata Entity:** [Q141493753](https://www.wikidata.org/wiki/Q141493753)

## Support & Security

- **Privacy & Security:** Endpoints are 100% read-only and stateless; zero personal data is required or stored by MCP tool calls.
- **Support Contact:** `hola@siilostomy.com` · [https://www.siilostomy.com/en/contact/](https://www.siilostomy.com/en/contact/)
- **Licence:** Documentation and client configuration examples in this repository are licensed under the [MIT License](./LICENSE).
