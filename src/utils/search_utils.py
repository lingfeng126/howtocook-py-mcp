"""
Recipe search utility functions.

This module provides core search functionality for the recipe search MCP tool including:
- Keyword matching in recipe names and descriptions
- Ingredient matching
- Result ranking and relevance scoring
- Search filtering by category and difficulty
"""

import re
from typing import List, Optional, Dict, Any
from ..types.models import Recipe, SimpleRecipe, SearchFilter
from ..utils.recipe_utils import simplify_recipe


# Security constants
MAX_KEYWORD_LENGTH = 1000
MAX_INGREDIENT_LENGTH = 100
MAX_CATEGORY_LENGTH = 100


def sanitize_search_term(term: str) -> str:
    """
    Sanitize search term to prevent injection and special characters.

    Args:
        term: Raw search term from user input

    Returns:
        Sanitized search term safe for processing
    """
    if not term:
        return ""

    # Remove potentially dangerous characters that could cause issues
    sanitized = re.sub(r'[<>"\'\&;|`{}[\]\\]', '', term)

    # Limit length to prevent DoS
    if len(sanitized) > MAX_KEYWORD_LENGTH:
        sanitized = sanitized[:MAX_KEYWORD_LENGTH]

    return sanitized.strip()


def validate_ingredient_name(ingredient: str) -> str:
    """
    Validate and sanitize ingredient name.

    Args:
        ingredient: Raw ingredient name

    Returns:
        Validated ingredient name

    Raises:
        ValueError: If ingredient name is invalid
    """
    if not isinstance(ingredient, str):
        raise ValueError("Ingredient must be a string")

    if not ingredient.strip():
        raise ValueError("Ingredient cannot be empty")

    # Remove special characters and limit length
    sanitized = re.sub(r'[<>"\'\&;|`{}[\]\\]', '', ingredient.strip())

    if len(sanitized) > MAX_INGREDIENT_LENGTH:
        raise ValueError(f"Ingredient name too long (max {MAX_INGREDIENT_LENGTH} characters)")

    if not sanitized:
        raise ValueError("Ingredient contains only invalid characters")

    return sanitized


def match_keywords(recipes: List[Recipe], keywords: str) -> List[Recipe]:
    """
    Find recipes containing keywords in name or description.

    Args:
        recipes: List of recipes to search
        keywords: Keywords to search for (case-insensitive)

    Returns:
        List of recipes matching the keywords
    """
    if not keywords or not keywords.strip():
        return []

    # Sanitize keywords to prevent injection attacks
    sanitized_keywords = sanitize_search_term(keywords)
    if not sanitized_keywords:
        return []

    # Split keywords into individual terms
    keyword_terms = [term.strip() for term in sanitized_keywords.split() if term.strip()]
    if not keyword_terms:
        return []

    matched_recipes = []

    for recipe in recipes:
        recipe_text = f"{recipe.name} {recipe.description}".lower()

        # Check if all keyword terms are present
        if all(term.lower() in recipe_text for term in keyword_terms):
            matched_recipes.append(recipe)

    return matched_recipes


def match_ingredients(recipes: List[Recipe], ingredients: List[str]) -> List[Recipe]:
    """
    Find recipes containing specified ingredients.

    Args:
        recipes: List of recipes to search
        ingredients: List of ingredient names to match

    Returns:
        List of recipes containing the specified ingredients
    """
    if not ingredients:
        return []

    # Validate and sanitize all ingredients
    search_ingredients = []
    for ingredient in ingredients:
        try:
            validated = validate_ingredient_name(ingredient)
            search_ingredients.append(validated.lower())
        except ValueError:
            # Skip invalid ingredients but continue with valid ones
            continue

    if not search_ingredients:
        return []

    matched_recipes = []

    for recipe in recipes:
        recipe_ingredients = [ing.name.lower() for ing in recipe.ingredients]

        # Check if all search ingredients are present in recipe ingredients
        if all(search_ing in recipe_ing for search_ing in search_ingredients
               for recipe_ing in recipe_ingredients):
            matched_recipes.append(recipe)

    return matched_recipes


def filter_by_category(recipes: List[Recipe], category: Optional[str]) -> List[Recipe]:
    """
    Filter recipes by category.

    Args:
        recipes: List of recipes to filter
        category: Category to filter by (None means no filtering)

    Returns:
        List of recipes in the specified category
    """
    if not category:
        return recipes

    return [recipe for recipe in recipes if recipe.category == category]


def filter_by_difficulty(recipes: List[Recipe], difficulty: Optional[int]) -> List[Recipe]:
    """
    Filter recipes by difficulty level.

    Args:
        recipes: List of recipes to filter
        difficulty: Difficulty level to filter by (None means no filtering)

    Returns:
        List of recipes with the specified difficulty
    """
    if difficulty is None:
        return recipes

    return [recipe for recipe in recipes if recipe.difficulty == difficulty]


def rank_by_relevance(recipes: List[Recipe], search_filter: SearchFilter) -> List[Recipe]:
    """
    Rank search results by relevance.

    Args:
        recipes: List of matched recipes
        search_filter: Original search criteria for relevance calculation

    Returns:
        Recipes sorted by relevance (most relevant first)
    """
    if not recipes:
        return recipes

    scored_recipes = []

    for recipe in recipes:
        score = 0

        # Keyword relevance scoring
        if search_filter.keywords:
            keyword_terms = [term.lower() for term in search_filter.keywords.split()]
            recipe_text = f"{recipe.name} {recipe.description}".lower()

            # Higher score for keyword matches in name vs description
            for term in keyword_terms:
                if term in recipe.name.lower():
                    score += 10  # Name matches get higher score
                if term in recipe.description.lower():
                    score += 5   # Description matches get lower score

        # Ingredient relevance scoring
        if search_filter.ingredients:
            search_ingredients = [ing.lower() for ing in search_filter.ingredients]
            recipe_ingredients = [ing.name.lower() for ing in recipe.ingredients]

            # Score based on how many ingredients match
            matches = sum(1 for search_ing in search_ingredients
                        for recipe_ing in recipe_ingredients
                        if search_ing in recipe_ing)
            score += matches * 3

        scored_recipes.append((recipe, score))

    # Sort by score (descending) and return just the recipes
    scored_recipes.sort(key=lambda x: x[1], reverse=True)
    return [recipe for recipe, score in scored_recipes]


def apply_search_filters(recipes: List[Recipe], search_filter: SearchFilter) -> List[Recipe]:
    """
    Apply all search filters to a list of recipes.

    Args:
        recipes: List of recipes to filter
        search_filter: Search criteria

    Returns:
        Filtered and ranked list of recipes
    """
    # Start with all recipes
    filtered_recipes = recipes

    # Apply keyword search
    if search_filter.keywords:
        filtered_recipes = match_keywords(filtered_recipes, search_filter.keywords)

    # Apply ingredient search
    if search_filter.ingredients:
        filtered_recipes = match_ingredients(filtered_recipes, search_filter.ingredients)

    # Apply category filter
    if search_filter.category:
        filtered_recipes = filter_by_category(filtered_recipes, search_filter.category)

    # Apply difficulty filter
    if search_filter.difficulty is not None:
        filtered_recipes = filter_by_difficulty(filtered_recipes, search_filter.difficulty)

    # Rank by relevance
    filtered_recipes = rank_by_relevance(filtered_recipes, search_filter)

    # Apply max results limit
    if search_filter.max_results and len(filtered_recipes) > search_filter.max_results:
        filtered_recipes = filtered_recipes[:search_filter.max_results]

    return filtered_recipes


def convert_to_simple_recipes(recipes: List[Recipe]) -> List[SimpleRecipe]:
    """
    Convert Recipe objects to SimpleRecipe objects for API responses.

    Args:
        recipes: List of Recipe objects

    Returns:
        List of SimpleRecipe objects
    """
    from ..utils.recipe_utils import simplify_recipe
    return [simplify_recipe(recipe) for recipe in recipes]