# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

HowToCook-py-MCP is a Python-based Recipe Assistant MCP (Model Context Protocol) service that turns AI assistants into personal chefs. It provides intelligent recipe recommendations, meal planning, and grocery list generation based on user preferences and dietary restrictions.

## Development Commands

### Running the Server
```bash
python -m src.app
```
The MCP server runs on port 9000 using SSE (Server-Sent Events) protocol.

### Installing Dependencies
```bash
pip install -r requirements.txt
```

### Docker Build and Run
```bash
docker build -t howtocook-py-mcp .
docker run -p 9000:9000 howtocook-py-mcp
```

## Architecture

### Core Components

**MCP Server (`src/app.py`)**: Main FastMCP server instance exposing 4 culinary tools:
- `get_all_recipes()` - Returns all recipes in simplified format
- `get_recipes_by_category(category)` - Filters recipes by category
- `what_to_eat(people_count)` - Daily menu recommendations with smart meat/vegetable balancing
- `recommend_meals(people_count, allergies, avoid_items)` - Weekly meal planning with grocery lists

**Data Models (`src/types/models.py`)**: Pydantic models defining the data structure:
- `Recipe` - Complete recipe with ingredients, steps, timing
- `SimpleRecipe` - Simplified version for context management
- `NameOnlyRecipe` - Minimal version for large datasets
- `MealPlan` - 7-day meal structure with breakfast/lunch/dinner
- `DishRecommendation` - Single meal recommendations
- `GroceryList` - Categorized shopping lists with ingredient aggregation

**Data Layer (`src/data/recipes.py`)**: Handles recipe data fetching from remote JSON source:
- Remote URL: `https://mp-bc8d1f0a-3356-4a4e-8592-f73a3371baa2.cdn.bspapp.com/all_recipes.json`
- Async HTTP fetching with error handling
- No local caching - relies on remote availability

**Utilities (`src/utils/recipe_utils.py`)**: Recipe processing and simplification functions:
- `simplify_recipe()` - Creates context-optimized recipe versions
- `process_recipe_ingredients()` - Aggregates ingredients across meals
- `categorize_ingredients()` - Groups groceries by freshness, pantry, spices, others

### Intelligent Features

**Smart Meal Planning**:
- Balances meat and vegetable dishes based on people count
- Special logic for large groups (>8 people) to include seafood
- Meat type prioritization (pork → chicken → beef → lamb → duck → fish)
- Weekday vs weekend meal differentiation

**Dietary Filtering**:
- Ingredient-level allergen and avoidance filtering
- Comprehensive checking across all recipe components
- Supports both allergies (`allergies`) and preferences (`avoid_items`)

**Grocery List Generation**:
- Automatic ingredient consolidation with quantity aggregation
- Categorization: fresh produce, pantry staples, spices, others
- Recipe tracking for each ingredient

## Data Categories

Recipe categories include: 水产 (seafood), 早餐 (breakfast), 荤菜 (meat), 主食 (staples), 素菜 (vegetarian), 汤羹 (soups), 甜品 (desserts). The system dynamically maps broader categories like "素菜" to filter non-meat dishes.

## MCP Client Configuration

For Cursor or other MCP clients, add the server:
```json
{
  "mcpServers": {
    "how to cook": {
      "url": "http://localhost:9000/sse"
    }
  }
}
```

## Key Dependencies

- `mcp>=1.6.0` - Model Context Protocol framework
- `httpx>=0.28.1` - Async HTTP client for recipe data fetching
- `pydantic>=2.7.2` - Data validation and modeling

## MCP Server Development Guidelines

**Core Protocol Requirements:**
- All messages between MCP clients and servers MUST follow JSON-RPC 2.0 specification
- Tool responses MUST include either a `result` or `error` field, never both
- Tool errors SHOULD be reported inside the result object with `isError: true`, not as MCP protocol-level errors
- Use async/await patterns for all I/O operations (HTTP requests, database calls, etc.)

**Tool Design Principles:**
- Tools MUST have unique identifiers within the server's namespace
- Tools MUST include proper input schema validation using JSON Schema
- Tools SHOULD provide clear descriptions of what they do and when to use them
- Tool names should follow clear patterns (e.g., `get_recipes_by_category` rather than just `get`)

**Error Handling Standards:**
- Implement proper error handling for all external API calls
- Tool execution errors should return structured results with `isError: true`
- MCP protocol-level errors should only occur for tool discovery or server issues
- Always validate input parameters before processing

**Security Best Practices:**
- Validate all inputs to prevent injection attacks
- Implement proper access controls for sensitive operations
- Use secure token storage and OAuth best practices when authentication is required
- For HTTP transport, validate Origin headers and bind to localhost when running locally

**Response Format:**
- Return structured data using Pydantic models for consistency
- Use `ensure_ascii=False` for JSON responses containing non-ASCII characters
- Include appropriate metadata in responses when needed
- Handle large datasets by providing pagination or simplified data views

**Performance Considerations:**
- Use streaming responses for large data sets when appropriate
- Implement context optimization to avoid AI context limits
- Cache external API responses when appropriate to improve performance
- Use connection pooling for HTTP requests

## Development Notes

- Recipe data is in Chinese and targets Chinese-speaking users
- Context optimization is critical - `get_all_recipes()` returns minimal data to avoid AI context limits
- Error handling in data fetching returns empty lists rather than cached data
- All async operations use httpx for non-blocking I/O
- JSON responses use `ensure_ascii=False` for proper Chinese character support