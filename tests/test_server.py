"""Tests for MCP server."""
import pytest
import json

from src.server import (
    handle_get_today_prices,
    handle_get_vegetable_price,
    handle_get_price_history,
    handle_get_price_trend,
    handle_compare_with_yesterday,
    handle_get_cheapest_vegetables,
    handle_get_markets,
    handle_update_prices
)


class TestMCPServer:
    """Test suite for MCP server handlers."""

    @pytest.mark.asyncio
    async def test_get_today_prices(self):
        """Test today prices."""
        result = await handle_get_today_prices({"market": "koyambedu"})
        assert len(result) == 1
        data = json.loads(result[0].text)
        assert data["status"] in ["success", "no_data"]

    @pytest.mark.asyncio
    async def test_get_markets(self):
        """Test markets listing."""
        result = await handle_get_markets({})
        data = json.loads(result[0].text)
        assert data["status"] == "success"
        assert len(data["markets"]) > 0

    @pytest.mark.asyncio
    async def test_get_vegetable_price_no_name(self):
        """Test vegetable price without name."""
        result = await handle_get_vegetable_price({})
        data = json.loads(result[0].text)
        assert data["status"] == "error"
