"""
Recipe search MCP tool implementation.

This module provides the search_recipes tool for the MCP server, allowing users to
search for recipes by keywords, ingredients, category, and difficulty.
"""

import time
import json
from typing import Optional, List, Dict, Any
from mcp.server import FastMCP

from ..data.recipes import fetch_recipes
from ..types.models import SearchFilter, SearchResponse
from ..utils.search_utils import apply_search_filters, convert_to_simple_recipes, MAX_KEYWORD_LENGTH, MAX_INGREDIENT_LENGTH, MAX_CATEGORY_LENGTH


def validate_search_params(
    keywords: Optional[str] = None,
    ingredients: Optional[List[str]] = None,
    category: Optional[str] = None,
    difficulty: Optional[int] = None,
    max_results: Optional[int] = None
) -> None:
    """
    Validate search parameters with comprehensive security checks.

    Args:
        keywords: Keywords to search for
        ingredients: List of ingredients to match
        category: Recipe category filter
        difficulty: Difficulty level filter
        max_results: Maximum number of results to return

    Raises:
        ValueError: If parameters are invalid
    """
    # At least one search criterion must be provided
    if not any([keywords, ingredients, category, difficulty is not None]):
        raise ValueError("At least one search criterion must be provided")

    # Validate keyword type and length
    if keywords is not None:
        if not isinstance(keywords, str):
            raise ValueError("Keywords must be a string")
        if len(keywords) > MAX_KEYWORD_LENGTH:
            raise ValueError(f"Keywords too long (max {MAX_KEYWORD_LENGTH} characters)")
        if not keywords.strip():
            raise ValueError("Keywords cannot be empty or whitespace only")

    # Validate ingredients type and count
    if ingredients is not None:
        if not isinstance(ingredients, list):
            raise ValueError("Ingredients must be a list")
        if len(ingredients) > 50:  # Prevent resource exhaustion
            raise ValueError("Too many ingredients provided (maximum 50 allowed)")

        # Validate each ingredient
        for i, ingredient in enumerate(ingredients):
            if not isinstance(ingredient, str):
                raise ValueError(f"Ingredient at index {i} must be a string")
            if len(ingredient) > MAX_INGREDIENT_LENGTH:
                raise ValueError(f"Ingredient at index {i} too long (max {MAX_INGREDIENT_LENGTH} characters)")

    # Validate category type and length
    if category is not None:
        if not isinstance(category, str):
            raise ValueError("Category must be a string")
        if len(category) > MAX_CATEGORY_LENGTH:
            raise ValueError(f"Category too long (max {MAX_CATEGORY_LENGTH} characters)")
        if not category.strip():
            raise ValueError("Category cannot be empty or whitespace only")

    # Validate difficulty range
    if difficulty is not None:
        if not isinstance(difficulty, int):
            raise ValueError("Difficulty must be an integer")
        if difficulty < 1 or difficulty > 5:
            raise ValueError("Difficulty must be between 1 and 5")

    # Validate max_results
    if max_results is not None:
        if not isinstance(max_results, int):
            raise ValueError("Max results must be an integer")
        if max_results <= 0:
            raise ValueError("Max results must be a positive integer")
        if max_results > 1000:  # Prevent resource exhaustion
            raise ValueError("Max results too large (maximum 1000 allowed)")


async def search_recipes(
    keywords: Optional[str] = None,
    ingredients: Optional[List[str]] = None,
    category: Optional[str] = None,
    difficulty: Optional[int] = None,
    max_results: Optional[int] = 50
) -> str:
    """
    Search recipes based on various criteria.

    Args:
        keywords: Keywords to search for in recipe names and descriptions
        ingredients: List of ingredients to match
        category: Filter by recipe category
        difficulty: Filter by difficulty level (1-5)
        max_results: Maximum number of results to return (default: 50)

    Returns:
        JSON string containing search results

    Raises:
        ValueError: If search parameters are invalid
    """
    # Start timing for performance measurement
    start_time = time.time()

    # Validate search parameters
    validate_search_params(keywords, ingredients, category, difficulty, max_results)

    # Create search filter
    search_filter = SearchFilter(
        keywords=keywords,
        ingredients=ingredients or [],
        category=category,
        difficulty=difficulty,
        max_results=max_results
    )

    try:
        # Fetch all recipes from data source
        all_recipes = await fetch_recipes()
        if not all_recipes:
            # Return empty results if no recipes available
            response = SearchResponse(
                results=[],
                total_count=0,
                search_filters=search_filter.model_dump(),
                message="No recipes available",
                execution_time_ms=int((time.time() - start_time) * 1000)
            )
            return response.model_dump_json(ensure_ascii=False, indent=2)

        # Apply search filters
        matched_recipes = apply_search_filters(all_recipes, search_filter)

        # Convert to simple recipes for response
        simple_recipes = convert_to_simple_recipes(matched_recipes)

        # Calculate execution time
        execution_time_ms = int((time.time() - start_time) * 1000)

        # Create response
        response = SearchResponse(
            results=simple_recipes,
            total_count=len(simple_recipes),
            search_filters=search_filter.model_dump(),
            message=f"Found {len(simple_recipes)} recipes matching search criteria",
            execution_time_ms=execution_time_ms
        )

        return response.model_dump_json(ensure_ascii=False, indent=2)

    except Exception as error:
        # Handle any unexpected errors without exposing sensitive information
        execution_time_ms = int((time.time() - start_time) * 1000)

        # Log the actual error for debugging (but don't expose to user)
        import logging
        logging.getLogger(__name__).error(f"Search error: {error}", exc_info=True)

        # Return generic error message to prevent information disclosure
        response = SearchResponse(
            results=[],
            total_count=0,
            search_filters=search_filter.model_dump(),
            message="Search service temporarily unavailable. Please try again later.",
            execution_time_ms=execution_time_ms
        )
        return response.model_dump_json(ensure_ascii=False, indent=2)


def register_search_tool(app: FastMCP) -> None:
    """
    Register the search_recipes tool with the FastMCP application.

    Args:
        app: FastMCP application instance
    """

    @app.tool()
    async def search_recipes_tool(
        keywords: Optional[str] = None,
        ingredients: Optional[List[str]] = None,
        category: Optional[str] = None,
        difficulty: Optional[int] = None,
        max_results: Optional[int] = 50
    ) -> str:
        """
        Search recipes by keywords, ingredients, category, or difficulty.

        This tool allows users to search through the recipe database using various criteria.
        You can search by keywords in recipe names and descriptions, filter by ingredients,
        limit results to specific categories, or filter by difficulty level.

        Args:
            keywords: Keywords to search for in recipe names and descriptions.
                     Example: "家常菜", "番茄", "汤"
            ingredients: List of ingredients to find in recipes.
                        Example: ["鸡蛋", "西红柿", "葱"]
            category: Recipe category to filter by.
                     Examples: "荤菜", "素菜", "汤羹", "主食", "早餐"
            difficulty: Difficulty level (1=easiest, 5=hardest).
            max_results: Maximum number of results to return (default: 50).

        Returns:
            JSON string containing search results with recipe information,
            total count, and execution metadata.

        Examples:
            # Search by keywords
            search_recipes_tool(keywords="番茄鸡蛋")

            # Search by ingredients
            search_recipes_tool(ingredients=["鸡蛋", "西红柿"])

            # Search with category filter
            search_recipes_tool(keywords="家常", category="荤菜")

            # Search with difficulty filter
            search_recipes_tool(keywords="汤", difficulty=2)

            # Complex search
            search_recipes_tool(
                keywords="简单",
                ingredients=["鸡蛋"],
                category="素菜",
                difficulty=1,
                max_results=10
            )
        """
        return await search_recipes(
            keywords=keywords,
            ingredients=ingredients,
            category=category,
            difficulty=difficulty,
            max_results=max_results
        )