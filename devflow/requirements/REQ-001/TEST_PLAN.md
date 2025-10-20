# Test Plan for REQ-001 - add mcp tool for recipe searching

## Overview
- **Task**: REQ-001 - add mcp tool for recipe searching
- **Implementation Location**: src/tools/search_recipes.py, src/utils/search_utils.py, src/types/models.py
- **Test Strategy**: Comprehensive test coverage using TDD methodology with contract, integration, unit, and performance tests
- **Coverage Target**: ≥90% line coverage, ≥85% branch coverage, ≥95% function coverage

## Test Categories

### 1. Contract Tests (Phase 2 Priority)
**Purpose**: Verify API contracts and interface compliance

#### File: tests/test_search_recipes.py
- **Function**: `search_recipes()`
  - Test: should handle keyword search with valid results
  - Test: should handle ingredient search with accurate matching
  - Test: should apply category filtering correctly
  - Test: should apply difficulty filtering correctly
  - Test: should validate input parameters properly
  - Test: should handle empty search results gracefully
  - Test: should enforce at least one search criterion
  - Expected coverage: 100%

#### File: tests/test_search_integration.py
- **Function**: MCP tool registration
  - Test: should register search_recipes_tool with FastMCP
  - Test: should execute through MCP protocol correctly
  - Test: should return properly formatted JSON responses
  - Expected coverage: 100%

### 2. Unit Tests (Phase 5 Polish)
**Purpose**: Test individual functions in isolation

#### File: tests/test_search_utils.py
- **Function**: `match_keywords()`
  - Test: should find recipes containing keywords in name/description
  - Test: should handle case-insensitive matching
  - Test: should handle multiple keyword terms
  - Test: should return empty list for empty keywords
  - Test: should handle special characters in keywords
  - Expected coverage: 95%

- **Function**: `match_ingredients()`
  - Test: should find recipes containing ALL specified ingredients
  - Test: should handle case-insensitive ingredient matching
  - Test: should handle partial ingredient name matching
  - Test: should return empty list for empty ingredient list
  - Test: should handle duplicate ingredient names
  - Expected coverage: 95%

- **Function**: `filter_by_category()`
  - Test: should filter recipes by exact category match
  - Test: should return all recipes when category is None
  - Test: should handle invalid category names gracefully
  - Expected coverage: 90%

- **Function**: `filter_by_difficulty()`
  - Test: should filter recipes by exact difficulty level
  - Test: should return all recipes when difficulty is None
  - Test: should validate difficulty range (1-5)
  - Expected coverage: 90%

- **Function**: `rank_by_relevance()`
  - Test: should rank recipes by keyword relevance (name > description)
  - Test: should rank recipes by ingredient match count
  - Test: should handle empty recipe list
  - Test: should maintain stable ordering for equal scores
  - Expected coverage: 90%

- **Function**: `apply_search_filters()`
  - Test: should apply all filters in correct sequence
  - Test: should handle combined search criteria
  - Test: should respect max_results limit
  - Expected coverage: 95%

#### File: tests/test_search_recipes_unit.py
- **Function**: `validate_search_params()`
  - Test: should validate at least one search criterion
  - Test: should validate keyword parameter type
  - Test: should validate ingredients parameter type
  - Test: should validate difficulty range (1-5)
  - Test: should validate max_results positive integer
  - Expected coverage: 100%

### 3. Integration Tests (Phase 2 Priority)
**Purpose**: Test user story flows and system integration

#### File: tests/test_search_integration.py
- **User Story**: Search recipes by keywords (US1)
  - Test: should search recipe names and descriptions
  - Test: should return relevant results ranked by relevance
  - Test: should handle keywords with no matches
  - Expected coverage: 90%

- **User Story**: Search recipes by ingredients (US2)
  - Test: should find recipes containing ALL specified ingredients
  - Test: should rank by number of matching ingredients
  - Test: should handle ingredient searches with no results
  - Expected coverage: 90%

- **User Story**: Filter by category (US3)
  - Test: should filter search results by recipe category
  - Test: should work with keyword and ingredient searches
  - Expected coverage: 85%

- **User Story**: Filter by difficulty (US4)
  - Test: should filter search results by difficulty level
  - Test: should work with all search types
  - Expected coverage: 85%

- **MCP Integration**: FastMCP framework
  - Test: should integrate with existing 4 tools without conflict
  - Test: should maintain consistent JSON response format
  - Test: should not impact performance of existing tools
  - Expected coverage: 90%

### 4. Performance Tests (Phase 5 Polish)
**Purpose**: Verify performance meets NFR requirements

#### File: tests/test_search_performance.py
- **Search Response Time**
  - Test: should complete keyword search within 1 second (p95)
  - Test: should complete ingredient search within 1 second (p95)
  - Test: should handle concurrent search requests (10/sec)
  - Expected coverage: 80%

- **Search Scalability**
  - Test: should handle large recipe datasets efficiently
  - Test: should respect max_results limit for performance
  - Expected coverage: 80%

### 5. Edge Case & Error Handling Tests
**Purpose**: Verify robust error handling and edge cases

#### File: tests/test_search_edge_cases.py
- **Input Validation**
  - Test: should handle None values gracefully
  - Test: should handle empty strings and lists
  - Test: should handle special characters and Unicode
  - Test: should handle extremely long search terms
  - Expected coverage: 90%

- **Error Handling**
  - Test: should provide clear error messages for invalid inputs
  - Test: should handle recipe data format inconsistencies
  - Test: should handle missing recipe data gracefully
  - Expected coverage: 90%

### 6. Security Tests (Phase 5 Polish)
**Purpose**: Verify security requirements are met

#### File: tests/test_search_security.py
- **Input Sanitization**
  - Test: should prevent injection attacks in keywords
  - Test: should sanitize ingredient names properly
  - Test: should handle malicious input attempts
  - Expected coverage: 85%

- **Data Protection**
  - Test: should not expose sensitive recipe data
  - Test: should filter inappropriate content if present
  - Expected coverage: 80%

## Test Implementation Guide

### Test File Structure
```
tests/
├── test_search_recipes.py          # Contract tests for search_recipes function
├── test_search_integration.py      # Integration tests with FastMCP
├── test_search_utils.py           # Unit tests for search utilities
├── test_search_recipes_unit.py    # Unit tests for search_recipes module
├── test_search_performance.py     # Performance tests
├── test_search_edge_cases.py      # Edge case and error handling tests
├── test_search_security.py        # Security tests
└── test_basic_import.py           # Basic import validation
```

### Sample Test Code Templates

#### Contract Test Example
```python
def test_keyword_search_basic(self):
    """Test that keyword search returns recipes matching terms in name/description."""
    if not IMPORTS_AVAILABLE:
        pytest.skip("search_recipes module not yet implemented")

    result = search_recipes(keywords="番茄")

    assert isinstance(result, str)  # Should return JSON string
    data = json.loads(result)
    assert "results" in data
    assert len(data["results"]) > 0

    # Check that results contain the keyword
    for recipe in data["results"]:
        assert "番茄" in recipe["name"] or "番茄" in recipe["description"]
```

#### Unit Test Example
```python
def test_match_keywords_case_insensitive(self):
    """Test keyword matching is case insensitive."""
    recipes = [create_test_recipe(name="番茄鸡蛋", description="家常菜")]

    result = match_keywords(recipes, "番茄")

    assert len(result) == 1
    assert result[0].name == "番茄鸡蛋"

def test_match_keywords_multiple_terms(self):
    """Test matching multiple keyword terms."""
    recipes = [
        create_test_recipe(name="番茄鸡蛋", description="家常菜"),
        create_test_recipe(name="土豆丝", description="清爽小菜")
    ]

    result = match_keywords(recipes, "番茄 家常")

    assert len(result) == 1
    assert result[0].name == "番茄鸡蛋"
```

#### Integration Test Example
```python
@pytest.mark.asyncio
async def test_mcp_tool_execution(self):
    """Test that the search tool can be called through MCP protocol."""
    # Mock the FastMCP tool call mechanism
    with patch('src.tools.search_recipes.search_recipes') as mock_search:
        mock_search.return_value = '{"results": [], "total_count": 0}'

        # Simulate MCP tool call
        result = await call_mcp_tool('search_recipes_tool', keywords="测试")

        assert isinstance(result, str)
        mock_search.assert_called_once_with(keywords="测试")
```

## Quality Gates

### Coverage Requirements
- [ ] Unit test coverage ≥ 90% (lines)
- [ ] Branch coverage ≥ 85%
- [ ] Function coverage ≥ 95%
- [ ] Integration test coverage ≥ 90%
- [ ] Contract test coverage = 100%

### Functional Requirements
- [ ] All user stories pass acceptance criteria
- [ ] All search types work correctly (keywords, ingredients, category, difficulty)
- [ ] Input validation works for all parameters
- [ ] Error handling covers all edge cases
- [ ] Performance meets <1 second response time requirement

### Integration Requirements
- [ ] Search tool integrates with FastMCP framework
- [ ] No impact on existing 4 tools performance
- [ ] Consistent JSON response format
- [ ] Proper tool registration and discovery

### Security Requirements
- [ ] Input validation prevents injection attacks
- [ ] No hardcoded secrets or sensitive data exposure
- [ ] Proper error message sanitization

## Execution Commands

### Run All Tests
```bash
# Run complete test suite
pytest tests/ -v --cov=src --cov-report=html --cov-report=term-missing

# Run with performance tests
pytest tests/ -v --cov=src --performance-tests
```

### Run Specific Test Categories
```bash
# Run contract tests only
pytest tests/test_search_recipes.py tests/test_search_integration.py -v

# Run unit tests only
pytest tests/test_search_utils.py tests/test_search_recipes_unit.py -v

# Run performance tests
pytest tests/test_search_performance.py -v --benchmark-only

# Run security tests
pytest tests/test_search_security.py -v
```

### Coverage Analysis
```bash
# Generate coverage report
pytest --cov=src --cov-report=html tests/
open htmlcov/index.html

# Check coverage thresholds
pytest --cov=src --cov-fail-under=90 tests/
```

## Test Data Management

### Test Recipe Data
- Use predefined test recipes for consistent testing
- Include edge cases (empty recipes, special characters, etc.)
- Mock external dependencies (recipe data source)

### Mock Strategy
- Mock `fetch_recipes()` for consistent test data
- Mock FastMCP framework for integration tests
- Use fixtures for common test data

## Test Environment Requirements

### Dependencies
- pytest >= 7.0.0
- pytest-asyncio for async tests
- pytest-cov for coverage analysis
- pytest-benchmark for performance tests

### Test Data Files
- `tests/fixtures/test_recipes.json` - Sample recipe data
- `tests/fixtures/expected_results.json` - Expected search results

## TDD Compliance Checklist

### Phase 2: Tests First ✅
- [x] Contract tests written before implementation
- [x] Tests should fail initially (no implementation)
- [x] All acceptance criteria covered by tests
- [x] Edge cases and error scenarios included

### Phase 3: Implementation
- [ ] All failing tests now pass after implementation
- [ ] No test modifications to make code pass
- [ ] Implementation driven by test requirements

### Phase 5: Polish
- [ ] Additional unit tests for complex functions
- [ ] Performance tests validate NFR compliance
- [ ] Security tests verify input validation

## Success Metrics

### Primary Metrics
- **Test Coverage**: ≥90% line coverage achieved
- **Test Success Rate**: 100% tests passing consistently
- **Performance**: <1 second search response time (p95)
- **Integration**: Seamless FastMCP integration

### Secondary Metrics
- **Test Execution Time**: Complete test suite <30 seconds
- **Flaky Tests**: 0% flaky test rate
- **Code Quality**: No code smells or security issues detected

## Risk Mitigation

### Technical Risks
- **Search Performance**: Early performance testing, result limiting
- **Integration Issues**: Comprehensive integration tests, mock external dependencies
- **Data Format Changes**: Defensive programming, abstract search logic

### Test Risks
- **Flaky Tests**: Use deterministic test data, proper async handling
- **Coverage Gaps**: Regular coverage analysis, edge case testing
- **Slow Tests**: Optimize test data, use mocks appropriately

---

**Generated by**: qa-tester agent
**Based on**: CC-DevFlow Constitution v2.0.0
**Template Version**: 2.0.0 (TDD-First)
**Next Step**: Execute tests and generate TEST_REPORT.md