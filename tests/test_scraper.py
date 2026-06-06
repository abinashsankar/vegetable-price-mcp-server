"""Tests for Vegetable Price scraper."""
import pytest
from datetime import datetime, date
from pathlib import Path

from src.scraper import VegetablePriceScraper
from src.models import VegetablePrice


class TestVegetablePriceScraper:
    """Test suite for VegetablePriceScraper."""

    @pytest.fixture
    def scraper(self, tmp_path):
        """Create scraper with temp cache."""
        return VegetablePriceScraper(cache_dir=str(tmp_path))

    def test_init(self, scraper):
        """Test scraper initialization."""
        assert scraper is not None
        assert scraper.CACHE_DIR.exists()
        assert scraper.DB_FILE.exists()

    def test_parse_price(self, scraper):
        """Test price parsing."""
        assert scraper._parse_price("Rs. 34") == 34.0
        assert scraper._parse_price("34") == 34.0
        assert scraper._parse_price("Rs. 41 - 51") == 41.0
        assert scraper._parse_price("") == 0.0

    def test_extract_tamil_name(self, scraper):
        """Test Tamil name extraction."""
        eng, tam = scraper._extract_tamil_name("Tomato (தக்காளி)")
        assert eng == "Tomato"
        assert tam == "தக்காளி"

        eng, tam = scraper._extract_tamil_name("Onion Big")
        assert eng == "Onion Big"
        assert tam == ""

    def test_save_and_get_from_db(self, scraper):
        """Test database operations."""
        prices = [
            VegetablePrice(
                name="Tomato",
                name_tamil="தக்காளி",
                avg_price=34.0,
                min_price=41.0,
                max_price=51.0,
                unit="1kg",
                market="koyambedu",
                date=date.today()
            ),
            VegetablePrice(
                name="Onion",
                name_tamil="வெங்காயம்",
                avg_price=25.0,
                min_price=30.0,
                max_price=38.0,
                unit="1kg",
                market="koyambedu",
                date=date.today()
            )
        ]

        scraper.save_to_db(prices)

        # Get all
        results = scraper.get_prices_from_db(market="koyambedu")
        assert len(results) == 2

        # Get specific
        tomato = scraper.get_prices_from_db(market="koyambedu", vegetable="Tomato")
        assert len(tomato) == 1
        assert tomato[0].name == "Tomato"

    def test_get_cheapest(self, scraper):
        """Test cheapest vegetables filter."""
        prices = [
            VegetablePrice(name="Tomato", name_tamil="தக்காளி", avg_price=34.0, min_price=41.0, max_price=51.0, unit="1kg", market="koyambedu", date=date.today()),
            VegetablePrice(name="Potato", name_tamil="உருளைக்கிழங்கு", avg_price=23.0, min_price=28.0, max_price=35.0, unit="1kg", market="koyambedu", date=date.today()),
            VegetablePrice(name="Garlic", name_tamil="பூண்டு", avg_price=121.0, min_price=145.0, max_price=182.0, unit="1kg", market="koyambedu", date=date.today()),
        ]
        scraper.save_to_db(prices)

        cheap = scraper.get_cheapest_vegetables(market="koyambedu", max_price=50.0)
        assert len(cheap) == 2
        assert all(p.avg_price <= 50.0 for p in cheap)

    def test_get_markets(self, scraper):
        """Test market listing."""
        markets = scraper.get_markets()
        assert len(markets) > 0
        assert any(m.name == "koyambedu" for m in markets)

    def test_get_available_dates(self, scraper):
        """Test available dates."""
        prices = [
            VegetablePrice(name="Tomato", name_tamil="தக்காளி", avg_price=34.0, min_price=41.0, max_price=51.0, unit="1kg", market="koyambedu", date=date.today()),
        ]
        scraper.save_to_db(prices)

        dates = scraper.get_available_dates("koyambedu")
        assert len(dates) > 0
        assert dates[0] == date.today()
