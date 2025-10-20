# Delta Authoring Guide

Create capability-specific folders under this directory. Each capability must contain a `spec.md` file using the OpenSpec delta format:

```
## ADDED Requirements
### Requirement: <name>
The system SHALL ...

#### Scenario: <name>
- **WHEN** ...
- **THEN** ...

## MODIFIED Requirements
...

## REMOVED Requirements
...

## RENAMED Requirements
- FROM: Old name
- TO: New name
```

Always reference the latest `devflow/specs/<capability>/spec.md` before editing.
