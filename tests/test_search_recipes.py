"""
Test suite for recipe search functionality.

This module contains tests for the new search_recipes MCP tool including:
- Keyword search functionality
- Ingredient search functionality
- Category filtering
- Difficulty filtering
- Input validation
- Integration with FastMCP framework
"""

import pytest
from typing import List, Dict, Any
import json

# Import modules to test (these will be created during implementation)
try:
    from src.tools.search_recipes import search_recipes
    from src.types.models import SearchResult, SearchFilter
    from src.utils.search_utils import match_keywords, match_ingredients
    IMPORTS_AVAILABLE = True
except ImportError:
    IMPORTS_AVAILABLE = False


class TestSearchRecipes:
    """Test suite for recipe search functionality."""

    def test_keyword_search_basic(self):
        """Test that keyword search returns recipes matching terms in name/description."""
        if not IMPORTS_AVAILABLE:
            pytest.skip("search_recipes module not yet implemented")

        # This test should fail initially because search_recipes function doesn't exist
        result = search_recipes(keywords="番茄")

        assert isinstance(result, str)  # Should return JSON string
        data = json.loads(result)
        assert "results" in data
        assert len(data["results"]) > 0

        # Check that results contain the keyword
        for recipe in data["results"]:
            assert "番茄" in recipe["name"] or "番茄" in recipe["description"]

    def test_ingredient_search_basic(self):
        """Test that ingredient search returns recipes containing specified ingredients."""
        # This test should fail initially because search_recipes function doesn't exist
        result = search_recipes(ingredients=["鸡蛋", "西红柿"])

        assert isinstance(result, str)  # Should return JSON string
        data = json.loads(result)
        assert "results" in data

        # Check that results contain the specified ingredients
        for recipe in data["results"]:
            recipe_ingredients = [ing["name"] for ing in recipe["ingredients"]]
            assert any("鸡蛋" in ing or "西红柿" in ing for ing in recipe_ingredients)

    def test_search_with_category_filter(self):
        """Test that search results can be filtered by recipe category."""
        # This test should fail initially because search_recipes function doesn't exist
        result = search_recipes(keywords="家常", category="荤菜")

        assert isinstance(result, str)  # Should return JSON string
        data = json.loads(result)
        assert "results" in data

        # Check that all results are in the specified category
        for recipe in data["results"]:
            assert recipe["category"] == "荤菜"

    def test_search_with_difficulty_filter(self):
        """Test that search results can be filtered by difficulty level."""
        # This test should fail initially because search_recipes function doesn't exist
        result = search_recipes(keywords="汤", difficulty=1)

        assert isinstance(result, str)  # Should return JSON string
        data = json.loads(result)
        assert "results" in data

        # Check that all results have the specified difficulty
        for recipe in data["results"]:
            assert recipe["difficulty"] == 1

    def test_search_input_validation(self):
        """Test that invalid search inputs are properly validated and rejected."""
        # Test empty search parameters
        with pytest.raises(ValueError, match="At least one search criterion must be provided"):
            search_recipes()

        # Test invalid keyword types
        with pytest.raises(ValueError, match="Keywords must be a string"):
            search_recipes(keywords=123)

        # Test invalid ingredient types
        with pytest.raises(ValueError, match="Ingredients must be a list"):
            search_recipes(ingredients="not_a_list")

    def test_search_performance(self):
        """Test that search performance meets requirements (< 1 second)."""
        import time

        start_time = time.time()
        result = search_recipes(keywords="鸡蛋")
        end_time = time.time()

        # Search should complete within 1 second
        assert end_time - start_time < 1.0
        assert isinstance(result, str)

    def test_empty_search_results(self):
        """Test handling of empty search results."""
        result = search_recipes(keywords="不存在的菜名abc123")

        assert isinstance(result, str)  # Should return JSON string
        data = json.loads(result)
        assert "results" in data
        assert len(data["results"]) == 0
        assert "message" in data


class TestSearchIntegration:
    """Test integration with FastMCP framework."""

    def test_mcp_tool_registration(self):
        """Test that search_recipes tool is properly registered with FastMCP."""
        # This test will check that the tool is available in the MCP server
        # Implementation will depend on how we can access the FastMCP app registry
        pass

    def test_mcp_tool_execution(self):
        """Test that the search tool can be called through MCP protocol."""
        # This test will simulate an MCP tool call
        pass


if __name__ == "__main__":
    pytest.main([__file__, "-v"])