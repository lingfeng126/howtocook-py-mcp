# Tasks: REQ-001 - add mcp tool for recipe searching

**Status**: Draft
**Created**: 2025年10月20日 星期日 21:30:00
**Owner**: planner agent
**Type**: Requirement

## Task Overview

This document contains atomic tasks for implementing the recipe search MCP tool. Tasks are organized by user story and follow TDD methodology with tests first, then implementation.

**Execution Flow**: Tests → Implementation → Integration → Polish

---

## Phase 1: Setup & Foundation (Shared Infrastructure)

*These tasks establish the foundation for all user stories*

- [ ] **T001** [P] Setup test infrastructure and add search-related test files
  - **File**: `tests/test_search_recipes.py`
  - **Description**: Create test file structure for search functionality testing
  - **DoD**: Test file created with basic pytest structure, can run `pytest tests/test_search_recipes.py`
  - **Estimate**: 0.5 day

- [ ] **T002** [P] Add search result data models to support structured responses
  - **File**: `src/types/models.py`
  - **Description**: Add SearchResult and SearchFilter Pydantic models for type safety
  - **DoD**: New models compile, pass basic Pydantic validation tests
  - **Estimate**: 0.5 day

- [ ] **T003** [P] Create search utility functions for core search logic
  - **File**: `src/utils/search_utils.py`
  - **Description**: Create utility functions for keyword matching, ingredient matching, and result ranking
  - **DoD**: Utility functions created with basic functionality, can be imported and called
  - **Estimate**: 1 day

---

## Phase 2: Tests First (TDD - Contract & Integration Tests)

*⚠️ MUST COMPLETE BEFORE Phase 3 - All tests should fail initially*

- [ ] **T004** [P] Write contract test for keyword search functionality [US1]
  - **File**: `tests/test_search_recipes.py`
  - **Description**: Test that keyword search returns recipes matching terms in name/description
  - **DoD**: Test written, fails with "search_recipes function not found" error
  - **Estimate**: 0.5 day

- [ ] **T005** [P] Write contract test for ingredient search functionality [US2]
  - **File**: `tests/test_search_recipes.py`
  - **Description**: Test that ingredient search returns recipes containing specified ingredients
  - **DoD**: Test written, fails with "search_recipes function not found" error
  - **Estimate**: 0.5 day

- [ ] **T006** [P] Write contract test for category filtering [US3]
  - **File**: `tests/test_search_recipes.py`
  - **Description**: Test that search results can be filtered by recipe category
  - **DoD**: Test written, fails with "search_recipes function not found" error
  - **Estimate**: 0.5 day

- [ ] **T007** [P] Write contract test for difficulty filtering [US4]
  - **File**: `tests/test_search_recipes.py`
  - **Description**: Test that search results can be filtered by difficulty level
  - **DoD**: Test written, fails with "search_recipes function not found" error
  - **Estimate**: 0.5 day

- [ ] **T008** [P] Write integration test for search tool with MCP server [US1][US2]
  - **File**: `tests/test_search_integration.py`
  - **Description**: Test that search tool integrates properly with FastMCP framework
  - **DoD**: Integration test written, fails because search tool not implemented
  - **Estimate**: 0.5 day

- [ ] **T009** [P] Write validation test for search input parameters [US1][US2]
  - **File**: `tests/test_search_recipes.py`
  - **Description**: Test that invalid search inputs are properly validated and rejected
  - **DoD**: Validation tests written, fail due to missing validation logic
  - **Estimate**: 0.5 day

**✅ TEST VERIFICATION CHECKPOINT**: Run `pytest tests/test_search_recipes.py tests/test_search_integration.py` - all tests should fail, confirming test-first approach

---

## Phase 3: Core Implementation (P1 Stories - MVP)

### Story 1: Search Recipes by Keywords [US1] 🎯 MVP

**Goal**: Users can search recipes using keywords in recipe names and descriptions
**Independent Test**: Keyword search returns relevant recipes with name, description, ingredients

- [ ] **T010** Implement core keyword matching algorithm in search_utils
  - **File**: `src/utils/search_utils.py`
  - **Description**: Create `match_keywords()` function for case-insensitive keyword search
  - **DoD**: Function finds recipes containing keywords in name or description, handles empty results
  - **Estimate**: 1 day

- [ ] **T011** Implement keyword search results ranking
  - **File**: `src/utils/search_utils.py`
  - **Description**: Create `rank_by_relevance()` function to rank search results by keyword relevance
  - **DoD**: Results ranked by number of keyword matches, keyword position relevance
  - **Estimate**: 0.5 day

- [ ] **T012** Implement keyword search parameter validation
  - **File**: `src/utils/search_utils.py`
  - **Description**: Add input validation for keyword search parameters
  - **DoD**: Validates keyword strings, handles empty/invalid inputs, returns clear error messages
  - **Estimate**: 0.5 day

### Story 2: Search Recipes by Ingredients [US2] 🎯 MVP

**Goal**: Users can search for recipes that contain specific ingredients
**Independent Test**: Ingredient search returns recipes containing ALL specified ingredients

- [ ] **T013** [P] Implement ingredient matching algorithm in search_utils
  - **File**: `src/utils/search_utils.py`
  - **Description**: Create `match_ingredients()` function for ingredient-based recipe search
  - **DoD**: Function finds recipes containing ALL specified ingredients, case-insensitive matching
  - **Estimate**: 1 day

- [ ] **T014** [P] Implement ingredient search results ranking
  - **File**: `src/utils/search_utils.py`
  - **Description**: Enhance ranking to prioritize recipes with more matching ingredients
  - **DoD**: Recipes with more matching ingredients ranked higher, maintains relevance ordering
  - **Estimate**: 0.5 day

- [ ] **T015** [P] Implement ingredient search parameter validation
  - **File**: `src/utils/search_utils.py`
  - **Description**: Add validation for ingredient search parameters (list of strings)
  - **DoD**: Validates ingredient lists, handles empty lists, non-string items
  - **Estimate**: 0.5 day

### Story Integration: Combined Search Implementation

- [ ] **T016** Implement the main search_recipes MCP tool function
  - **File**: `src/app.py`
  - **Description**: Create `@app.tool()` decorated `search_recipes()` function with full search capabilities
  - **DoD**: Function accepts keywords, ingredients, category, difficulty parameters, returns JSON results
  - **Estimate**: 1 day

- [ ] **T017** Implement search result formatting and JSON response
  - **File**: `src/app.py`
  - **Description**: Format search results using existing JSON response patterns
  - **DoD**: Results formatted consistently with existing tools, include metadata and error handling
  - **Estimate**: 0.5 day

---

## Phase 4: Advanced Filtering (P2 Stories)

### Story 3: Filter Search Results by Category [US3]

**Goal**: Users can filter search results by recipe category
**Independent Test**: Category filtering works independently of search functionality

- [ ] **T018** [P] Implement category filtering logic in search_utils
  - **File**: `src/utils/search_utils.py`
  - **Description**: Create `filter_by_category()` function to filter results by recipe category
  - **DoD**: Filters results by single or multiple categories, handles invalid categories gracefully
  - **Estimate**: 0.5 day

- [ ] **T019** [P] Integrate category filtering with main search function
  - **File**: `src/app.py`
  - **Description**: Add category parameter to search_recipes tool and integrate filtering logic
  - **DoD**: Category filtering works with keyword and ingredient searches, maintains result ranking
  - **Estimate**: 0.5 day

### Story 4: Filter Search Results by Difficulty [US4]

**Goal**: Users can filter search results by cooking difficulty level
**Independent Test**: Difficulty filtering works independently of search functionality

- [ ] **T020** [P] Implement difficulty filtering logic in search_utils
  - **File**: `src/utils/search_utils.py`
  - **Description**: Create `filter_by_difficulty()` function for difficulty-based filtering
  - **DoD**: Filters by single difficulty or difficulty range, validates 1-5 scale
  - **Estimate**: 0.5 day

- [ ] **T021** [P] Integrate difficulty filtering with main search function
  - **File**: `src/app.py`
  - **Description**: Add difficulty parameter to search_recipes tool and integrate filtering
  - **DoD**: Difficulty filtering works with all search types, maintains relevance ranking
  - **Estimate**: 0.5 day

---

## Phase 5: Integration & Cross-Cutting Concerns

- [ ] **T022** [P] Add comprehensive error handling and validation
  - **File**: `src/app.py`
  - **Description**: Add robust error handling for all search scenarios with clear user messages
  - **DoD**: All error cases handled with meaningful messages, no uncaught exceptions
  - **Estimate**: 0.5 day

- [ ] **T023** [P] Add performance optimization and result limiting
  - **File**: `src/utils/search_utils.py`
  - **Description**: Implement search result limiting (max 50) and performance optimizations
  - **DoD**: Search performance < 1 second, results limited to prevent large responses
  - **Estimate**: 0.5 day

- [ ] **T024** [P] Add logging and monitoring for search functionality
  - **File**: `src/app.py`
  - **Description**: Add search query logging and performance metrics collection
  - **DoD**: Search queries logged, response times tracked, errors monitored
  - **Estimate**: 0.5 day

- [ ] **T025** [P] Update tool documentation and usage examples
  - **File**: `README.md`
  - **Description**: Update documentation with search tool usage examples and parameters
  - **DoD**: Documentation includes all search parameters, examples, and integration notes
  - **Estimate**: 0.5 day

- [ ] **T026** [P] Add comprehensive unit tests for search utilities
  - **File**: `tests/test_search_utils.py`
  - **Description**: Create comprehensive unit tests for all search utility functions
  - **DoD**: Unit test coverage > 90% for search utilities, edge cases covered
  - **Estimate**: 1 day

- [ ] **T027** [P] Add integration tests with existing MCP tools
  - **File**: `tests/test_mcp_integration.py`
  - **Description**: Test that search tool doesn't interfere with existing 4 tools
  - **DoD**: All existing tools work normally after search tool added, no performance degradation
  - **Estimate**: 0.5 day

- [ ] **T028** [P] Performance testing and optimization
  - **File**: `tests/test_search_performance.py`
  - **Description**: Create performance tests to verify < 1 second response time target
  - **DoD**: Performance tests pass, search response time < 1 second (p95)
  - **Estimate**: 0.5 day

---

## Phase 6: Polish & Final Verification

- [ ] **T029** Final integration testing and bug fixes
  - **File**: Multiple files as needed
  - **Description**: Comprehensive end-to-end testing, fix any remaining issues
  - **DoD**: All tests pass, search functionality works as specified, no regressions
  - **Estimate**: 0.5 day

- [ ] **T030** Code review and cleanup
  - **File**: All search-related files
  - **Description**: Code review for quality, consistency, and adherence to project standards
  - **DoD**: Code review completed, all feedback addressed, code ready for production
  - **Estimate**: 0.5 day

---

## User Story Completion Tracking

### User Story 1: Search Recipes by Keywords [US1] 🎯 MVP
- **Completion Criteria**: Users can search recipes using keywords in names/descriptions
- **Test Tasks**: T004, T008, T009
- **Implementation Tasks**: T010, T011, T012, T016, T017
- **Dependencies**: Phase 1, Phase 2 (tests first)
- **Estimated Completion**: End of Phase 3

### User Story 2: Search Recipes by Ingredients [US2] 🎯 MVP
- **Completion Criteria**: Users can search recipes containing specific ingredients
- **Test Tasks**: T005, T008, T009
- **Implementation Tasks**: T013, T014, T015, T016, T017
- **Dependencies**: Phase 1, Phase 2 (tests first)
- **Estimated Completion**: End of Phase 3

### User Story 3: Filter Search Results by Category [US3]
- **Completion Criteria**: Users can filter search results by recipe category
- **Test Tasks**: T006
- **Implementation Tasks**: T018, T019
- **Dependencies**: Phase 3 (core search implementation)
- **Estimated Completion**: End of Phase 4

### User Story 4: Filter Search Results by Difficulty [US4]
- **Completion Criteria**: Users can filter search results by difficulty level
- **Test Tasks**: T007
- **Implementation Tasks**: T020, T021
- **Dependencies**: Phase 3 (core search implementation)
- **Estimated Completion**: End of Phase 4

---

## Dependencies

### Task Dependencies
- **Phase 1**: No dependencies (foundation tasks)
- **Phase 2**: Depends on Phase 1 completion
- **Phase 3**: Depends on Phase 2 completion (tests first)
- **Phase 4**: Depends on Phase 3 completion (core search)
- **Phase 5**: Depends on Phase 4 completion (filtering)
- **Phase 6**: Depends on Phase 5 completion

### Story Completion Order
1. **US1 & US2 (P1 MVP)**: Phase 3 completion - Core search functionality
2. **US3 & US4 (P2)**: Phase 4 completion - Advanced filtering
3. **All Stories**: Phase 5-6 completion - Integration and polish

---

## Parallel Execution Examples

### Within Phase 1 (Setup)
```
T001 [P] - Create test files
T002 [P] - Add data models  ← Can run in parallel
T003 [P] - Create utilities ← Can run in parallel
```

### Within Phase 2 (Tests)
```
T004 [P] - Keyword search tests
T005 [P] - Ingredient search tests ← Can run in parallel
T006 [P] - Category filter tests
T007 [P] - Difficulty filter tests ← Can run in parallel
T008 [P] - Integration tests
T009 [P] - Validation tests ← Can run in parallel
```

### Within Phase 3 (Core Implementation)
```
US1 Tasks: T010 → T011 → T012
US2 Tasks: T013 → T014 → T015  ← Can run in parallel with US1
Integration: T016 → T017 (depends on both US1 & US2)
```

### Within Phase 4 (Filtering)
```
T018 [P] - Category filtering
T020 [P] - Difficulty filtering ← Can run in parallel
T019 - Category integration
T021 - Difficulty integration ← Can run in parallel
```

### Within Phase 5 (Cross-cutting)
```
T022 [P] - Error handling
T023 [P] - Performance optimization ← Can run in parallel
T024 [P] - Logging
T025 [P] - Documentation ← Can run in parallel
T026 [P] - Unit tests
T027 [P] - Integration tests ← Can run in parallel
T028 [P] - Performance tests ← Can run in parallel
```

---

## Implementation Strategy

### MVP First
- **Priority**: Implement US1 & US2 first for minimum viable product
- **Delivery**: Core search functionality available after Phase 3
- **Validation**: Independent test criteria met for both P1 stories

### Incremental Delivery
- **Phase 3**: Core search (keywords + ingredients) - MVP ready
- **Phase 4**: Advanced filtering - Enhanced functionality
- **Phase 5-6**: Production-ready features with monitoring

### Parallel Team Execution
- **Frontend**: US1 implementation can proceed in parallel with US2
- **Backend**: Integration tasks require completion of both search types
- **Testing**: All tests written upfront (Phase 2), then implementation

---

## Constitution Check

### Phase 1: Setup & Foundation
- **Article I**: Complete implementation only ✅
- **Article VI**: TDD approach with tests first ✅
- **Article VII**: Simple setup, minimal dependencies ✅
- **Article VIII**: Direct framework usage ✅

### Phase 2: Tests First
- **Article VI**: Test-Driven Development strictly enforced ✅
- **Article I**: Complete test coverage before implementation ✅

### Phase 3: Core Implementation
- **Article I**: Quality first, complete P1 stories ✅
- **Article II**: Architectural consistency with existing tools ✅
- **Article VII**: No over-engineering, simple search algorithm ✅

### Phase 4: Advanced Filtering
- **Article I**: Complete P2 stories ✅
- **Article VII**: Simple filtering extensions ✅

### Phase 5-6: Integration & Polish
- **Article III**: Security first with input validation ✅
- **Article IV**: Performance accountability ✅
- **Article V**: Maintainability with comprehensive tests ✅

---

## Risk Mitigation

### Technical Risks
- **Search Performance**: Early performance testing (T028), result limiting (T023)
- **Integration Issues**: Comprehensive integration tests (T008, T027)
- **Data Format Changes**: Defensive programming in search utilities

### Schedule Risks
- **Parallel Execution**: Identified parallel tasks to optimize timeline
- **MVP Focus**: P1 stories deliver value early, P2 enhancements later
- **Test-First**: Clear acceptance criteria prevent rework

---

## Total Estimates

- **Phase 1**: 2 days (Setup & Foundation)
- **Phase 2**: 2.5 days (Tests First)
- **Phase 3**: 4 days (Core Implementation - MVP)
- **Phase 4**: 2 days (Advanced Filtering)
- **Phase 5**: 4 days (Integration & Cross-cutting)
- **Phase 6**: 1 day (Polish & Final Verification)

**Total Estimated Time**: 15.5 days

**Critical Path**: Phase 1 → Phase 2 → Phase 3 (US1 or US2) → Phase 4 → Phase 5 → Phase 6

**MVP Delivery**: End of Phase 3 (8.5 days total)

---

**Generated by**: planner agent
**Based on**: CC-DevFlow Constitution v2.0.0
**Template Version**: 2.0.0
**Next Step**: Execute Phase 1 tasks to begin implementation