# 🥬 Vegetable Price MCP Server

MCP (Model Context Protocol) Server for live vegetable prices from Koyambedu and other markets via [vegetablemarketprice.com](https://vegetablemarketprice.com).

## Features

- 📊 **Live Prices** — Today's prices for 50+ vegetables
- 🏷️ **Tamil + English** — Bilingual vegetable names
- 📈 **Price History** — Track prices over last 7-30 days
- 📉 **Trend Analysis** — See what's getting cheaper or expensive
- 💰 **Budget Filter** — Find vegetables under your budget
- 🔄 **Daily Comparison** — Today vs yesterday price changes
- 🗄️ **SQLite Cache** — Fast local queries, scrape only when needed
- 🏪 **Multiple Markets** — Koyambedu, Tamil Nadu, Bangalore

## Installation

```bash
# Clone the repo
git clone https://github.com/abinashsankar/vegetable-price-mcp-server.git
cd vegetable-price-mcp-server

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Or install as package
pip install -e .
```

## Usage

### Run the MCP Server

```bash
# Using stdio transport (for MCP clients)
python -m src.server

# Or using the entry point
vegetable-price-mcp-server
```

### Connect with VS Code

Add to VS Code `settings.json`:

```json
{
  "mcp.servers": {
    "vegetable-prices": {
      "command": "python",
      "args": ["-m", "src.server"],
      "cwd": "/full/path/to/vegetable-price-mcp-server"
    }
  }
}
```

### Connect with Claude Desktop

Add to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "vegetable-prices": {
      "command": "python",
      "args": ["-m", "src.server"],
      "cwd": "/path/to/vegetable-price-mcp-server"
    }
  }
}
```

## Available Tools

### 1. `get_today_prices`
Get all vegetable prices for today:

```json
{
  "market": "koyambedu"
}
```

### 2. `get_vegetable_price`
Search for a specific vegetable:

```json
{
  "vegetable": "Tomato",
  "market": "koyambedu"
}
```

Works with Tamil names too:
```json
{
  "vegetable": "தக்காளி"
}
```

### 3. `get_price_history`
Get price history for trend analysis:

```json
{
  "vegetable": "Onion",
  "market": "koyambedu",
  "days": 7
}
```

### 4. `get_price_trend`
See if a vegetable is getting cheaper or expensive:

```json
{
  "vegetable": "Tomato",
  "market": "koyambedu"
}
```

Returns: `{"trend": "up", "change_percent": 15.5}`

### 5. `compare_with_yesterday`
Compare today vs yesterday:

```json
{
  "market": "koyambedu"
}
```

Returns biggest increases and decreases.

### 6. `get_cheapest_vegetables`
Budget shopping:

```json
{
  "max_price": 50,
  "market": "koyambedu"
}
```

### 7. `get_markets`
List available markets:

```json
{}
```

### 8. `update_prices`
Force refresh from website:

```json
{
  "market": "koyambedu"
}
```

## Example Queries

```
"What are today's vegetable prices in Koyambedu?"
"How much is tomato today?"
"Show me price history for onion last 7 days"
"Is tomato getting more expensive?"
"What vegetables are under Rs. 50 today?"
"What changed since yesterday?"
"Compare today vs yesterday prices"
"Update prices from website"
```

## Data Model

```
VegetablePrice
├── name (English)
├── name_tamil (Tamil)
├── avg_price (INR)
├── min_price (INR)
├── max_price (INR)
├── unit (1kg)
├── market (koyambedu)
└── date
```

## Architecture

```
┌─────────────────┐     ┌─────────────────────────┐     ┌─────────────────────────┐
│   MCP Client    │────▶│  Vegetable Price Server │────▶│  vegetablemarketprice   │
│  (Claude/VSCode)│     │                         │     │  .com                   │
└─────────────────┘     └─────────────────────────┘     └─────────────────────────┘
                               │
                               ▼
                        ┌─────────────────────────┐
                        │   SQLite Database       │
                        │   - prices table        │
                        │   - indexed by market   │
                        │   - auto-updates daily  │
                        └─────────────────────────┘
```

## Supported Markets

| Market | Location | Status |
|--------|----------|--------|
| Koyambedu | Chennai, Tamil Nadu | ✅ Active |
| Tamil Nadu | State Average | ✅ Active |
| Bangalore | Karnataka | ✅ Active |

## Price Categories

Each vegetable has:
- **Average Price** — Typical market rate
- **Min-Max Range** — Price spread (wholesale vs retail)
- **Unit** — Usually per kg

## Development

```bash
# Run tests
pytest

# Type checking
mypy src/

# Format code
black src/ tests/
isort src/ tests/
```

## Environment Variables

Copy `.env.example` to `.env`:

| Variable | Default | Description |
|----------|---------|-------------|
| `CACHE_DIR` | `.cache` | SQLite database location |
| `UPDATE_INTERVAL_HOURS` | `6` | Hours between auto-updates |
| `LOG_LEVEL` | `INFO` | Logging verbosity |
| `DEFAULT_MARKET` | `koyambedu` | Default market |

## Sample Data (Koyambedu — June 6, 2026)

| Vegetable | Tamil | Avg Price | Range |
|-----------|-------|-----------|-------|
| Onion Big | பெரிய வெங்காயம் | ₹25 | ₹30–38 |
| Tomato | தக்காளி | ₹34 | ₹41–51 |
| Potato | உருளைக்கிழங்கு | ₹23 | ₹28–35 |
| Green Chilli | பச்சை மிளகாய் | ₹56 | ₹67–84 |
| Garlic | பூண்டு | ₹121 | ₹145–182 |
| Ladies Finger | வெண்டைக்காய் | ₹39 | ₹47–59 |
| Carrot | கேரட் | ₹50 | ₹60–75 |
| Lemon | எலுமிச்சை | ₹130 | ₹156–195 |

## License

MIT License

## Disclaimer

This is an unofficial project. Prices are scraped from vegetablemarketprice.com and may have a slight delay. Always verify at your local market. Prices vary by vendor and quality.

---

Built for Tamil Nadu households 🏠🍅
