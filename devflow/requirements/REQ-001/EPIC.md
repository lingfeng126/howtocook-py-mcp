# Epic: REQ-001 - add mcp tool for recipe searching

**Status**: Draft
**Created**: 2025年10月20日 星期日 21:30:00
**Owner**: planner agent
**Type**: Requirement

## Overview

This Epic defines the implementation of a new MCP tool for recipe searching that will extend the existing HowToCook-py-MCP service. The tool will provide flexible search capabilities allowing users to find recipes by keywords and ingredients, with additional filtering options for category and difficulty.

## Executive Summary

### Problem Statement
Users of the HowToCook-py-MCP service currently have limited discovery options - they can only view all recipes or filter by predefined categories. There's no way to search for recipes based on specific ingredients they have available or search for recipes by keywords in recipe names and descriptions.

### Solution
Add a new MCP tool `search_recipes()` that supports:
- **Keyword Search**: Search recipe names and descriptions for specific terms
- **Ingredient Search**: Find recipes containing specific ingredients
- **Filtering**: Filter results by category and difficulty level
- **Relevance Ranking**: Return results ranked by relevance and match quality

### Success Metrics
- Search response time < 1 second (p95)
- Search success rate > 95%
- Users can find relevant recipes using natural search terms
- Integration with existing 4 tools without performance degradation

## Success Criteria

### Functional Success
- [ ] Users can search recipes by keywords with relevant results
- [ ] Users can search recipes by ingredients with accurate matching
- [ ] Search results include recipe name, description, and key ingredients
- [ ] Search results can be filtered by category (荤菜, 素菜, 主食, etc.)
- [ ] Search results can be filtered by difficulty level (1-5 scale)
- [ ] Empty search results provide clear feedback messages
- [ ] Invalid search inputs are properly validated and rejected

### Technical Success
- [ ] Search performance meets < 1 second response time target
- [ ] Search functionality integrates seamlessly with existing MCP tools
- [ ] Code follows existing patterns and architectural consistency
- [ ] No impact on performance of existing 4 tools
- [ ] Comprehensive test coverage (> 90%)

### User Experience Success
- [ ] Search tool discoverable and easy to use via MCP interface
- [ ] Search results are relevant and properly ranked
- [ ] Error messages are clear and actionable
- [ ] Search behavior is intuitive and matches user expectations

## Technical Approach

### Architecture Overview

**Phase -1 Constitutional Gates Analysis:**
- **Article VII - Simplicity Gate**: ✅ Single new tool, minimal dependencies, no future-proofing
- **Article VIII - Anti-Abstraction Gate**: ✅ Direct FastMCP framework usage, follows existing patterns
- **Article IX - Integration-First Gate**: ✅ Uses existing Recipe models, integrates with current data flow

**Complexity Tracking:**
| Violated Article | Specific Content | Justification | Mitigation |
|------------------|------------------|---------------|------------|
| None | - | - | Design follows Constitution principles |

### Implementation Strategy

**MVP First Approach:**
1. **Phase 1**: Core keyword and ingredient search functionality (P1 user stories)
2. **Phase 2**: Advanced filtering by category and difficulty (P2 user stories)
3. **Phase 3**: Performance optimization and monitoring

**Technical Design:**

```python
# New search tool signature
@app.tool()
async def search_recipes(
    keywords: Optional[str] = None,
    ingredients: Optional[List[str]] = None,
    category: Optional[str] = None,
    difficulty: Optional[int] = None
) -> str:
    """
    Search recipes by keywords, ingredients, and filters

    Args:
        keywords: Search terms to match in recipe names and descriptions
        ingredients: List of ingredients recipes must contain
        category: Filter by recipe category (荤菜, 素菜, 主食, etc.)
        difficulty: Filter by difficulty level (1-5 scale)

    Returns:
        JSON string with matching recipes and metadata
    """
```

**Search Algorithm:**
1. **Base Filtering**: Start with all recipes from existing `fetch_recipes()`
2. **Keyword Matching**: Case-insensitive search in `name` and `description` fields
3. **Ingredient Matching**: Case-insensitive matching against `ingredients.name` field
4. **Filter Application**: Apply category and difficulty filters
5. **Relevance Ranking**: Rank by number of matching criteria, keyword relevance
6. **Result Limiting**: Return maximum 50 results for performance

**Data Models:**
- Reuse existing `Recipe`, `SimpleRecipe`, `NameOnlyRecipe` models
- Add new `SearchResult` model for structured search responses
- Add new `SearchFilter` model for search parameters validation

**Integration Points:**
- Use existing `fetch_recipes()` data source
- Leverage existing `simplify_recipe()` utilities
- Follow FastMCP `@app.tool()` decorator pattern
- Maintain JSON response format consistency

### Performance Considerations

**Search Optimization:**
- In-memory search using existing recipe data (no external search engine)
- Efficient string matching with case normalization
- Early filtering to reduce result set size
- Result limiting to prevent large responses

**Caching Strategy:**
- No caching required for current scale (simple in-memory search)
- Future enhancement possibility if performance degrades

**Monitoring Integration:**
- Add search metrics to existing logging infrastructure
- Track search response times and success rates
- Monitor popular search terms for optimization

## Dependencies & Risks

### Dependencies
- **Existing MCP Service**: Must maintain compatibility with FastMCP framework
- **Recipe Data Structure**: Dependent on current Recipe model format
- **Utility Functions**: Relies on existing recipe simplification utilities

### Technical Risks
| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Search performance issues | Medium | High | Efficient algorithms, result limiting, performance testing |
| Integration complexity | Low | High | Follow existing patterns, thorough testing |
| Data format changes | Low | Medium | Abstract search logic, defensive programming |

### Business Risks
| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| User adoption low | Medium | Medium | Clear documentation, intuitive search behavior |
| Search relevance issues | Medium | Medium | User feedback integration, iterative improvement |

## Rollout Plan

### Phase 1: Core Search (P1 Stories) - 2-3 days
- Implement keyword search functionality
- Implement ingredient search functionality
- Basic validation and error handling
- Integration testing with existing tools

### Phase 2: Advanced Filtering (P2 Stories) - 1-2 days
- Add category filtering
- Add difficulty filtering
- Enhanced relevance ranking
- Performance optimization

### Phase 3: Polish & Monitoring - 1 day
- Comprehensive test coverage
- Error handling improvements
- Performance monitoring setup
- Documentation updates

### Rollback Strategy
- Search tool can be disabled without affecting existing 4 tools
- No changes to existing data structures or interfaces
- Simple code removal if rollback needed

## Definition of Done

### Code Quality
- [ ] All code follows existing project patterns and conventions
- [ ] Comprehensive unit test coverage (> 90%)
- [ ] Integration tests with existing MCP tools
- [ ] Performance benchmarks meet targets
- [ ] Code review completed and approved

### Documentation
- [ ] Tool documentation updated with search functionality
- [ ] API examples and usage patterns documented
- [ ] Integration notes for existing tool users

### Testing
- [ ] Unit tests for all search functions
- [ ] Integration tests with MCP server
- [ ] Performance tests under load
- [ ] User acceptance testing with sample searches

### Deployment
- [ ] Search tool successfully deployed to MCP server
- [ ] Existing tools continue to function normally
- [ ] Monitoring and logging operational
- [ ] User feedback collection mechanism in place

---

**Generated by**: planner agent
**Based on**: CC-DevFlow Constitution v2.0.0
**Template Version**: 2.0.0
**Next Step**: Generate detailed TASKS.md with atomic implementation tasks