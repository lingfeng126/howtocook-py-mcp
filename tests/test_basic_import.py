"""
Basic import tests to verify modules can be loaded correctly.
"""

import pytest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


def test_search_utils_import():
    """Test that search_utils module can be imported."""
    try:
        from utils.search_utils import match_keywords, match_ingredients
        assert True
    except ImportError as e:
        pytest.fail(f"Failed to import search_utils: {e}")


def test_search_recipes_import():
    """Test that search_recipes module can be imported."""
    try:
        from tools.search_recipes import search_recipes
        assert True
    except ImportError as e:
        pytest.fail(f"Failed to import search_recipes: {e}")


def test_models_import():
    """Test that models module can be imported with search classes."""
    try:
        from types.models import SearchFilter, SearchResponse, SearchResult
        assert True
    except ImportError as e:
        pytest.fail(f"Failed to import search models: {e}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])