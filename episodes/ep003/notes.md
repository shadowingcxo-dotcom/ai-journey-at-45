# EP003 · Separating field extraction from validation

The caller uses `ticket.get("reporter_id")` to extract the field. The validator rejects `None` and checks the remaining strings with `isdigit()`.

The assistant supplied the scaffold and suggested `isdigit()`. The learner edited the function and identified and removed an unreachable return.

The demo produced the expected results for all four examples. `"123"` passed. A missing field, a whitespace-only string, and `"12A"` each failed validation.
