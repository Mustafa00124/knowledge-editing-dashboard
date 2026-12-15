# Lead's own checks of auditor claims

## RippleEdits scorer (src/queryexecutor.py, `_verify_answer`, read only; nothing executed)
```python
for answer in correct_answer:
    if True not in [possible_answer in model_answer for possible_answer in answer]:
        return False
return True
```
- Empty gold auto-passes: CONFIRMED (loop body never runs, returns True).
- Case-sensitive substring match ("male" in "female" is True): CONFIRMED (`in` on raw strings, no lowercasing).
- Every gold answer must be matched, not any one: CONFIRMED (returns False if any answer group lacks a match).
- Generation: greedy, 30 new tokens (`answer_length=30`).
