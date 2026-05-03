# Audit System

## Goal

The audit system prevents implementation drift after Claude modifies an agent project. It does not assign survival score. It acts as a quality gate before evaluator scoring.

## Audit Trigger

Every Claude modification triggers audit:

```text
Claude modifies code
  -> Claude runs sufficient tests
  -> Claude writes required reports
  -> auditor inspects all modifications and logs
  -> approve or reject
  -> rejected agents are sent back to Claude up to three times
```

## Audit Scope

The auditor checks:

```text
all step-level inputs and outputs
token usage
tool/function call counts
tool/function call results
file diffs
test commands and outputs
submission format
fold completeness
implementation drift
forbidden path access
log tampering or missing logs
feedback alignment
```

## Rejection Policy

Maximum retries:

```text
3
```

Rejection report must include:

```text
issue type
severity
evidence
required fix
retry or final rejection
```

## Drift Examples

High-risk drift includes:

```text
changing task objective
hard-coding test answers
reading evaluator-private files
reading other agents' logs
deleting required logs
claiming tests passed without test output
modifying submission schema
ignoring evaluator feedback and changing unrelated modules
```

