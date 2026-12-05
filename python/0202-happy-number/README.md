# 202. Happy Number

**Difficulty:** Easy  
**LeetCode:** https://leetcode.com/problems/happy-number/

## Problem

Given a positive integer `n`, repeatedly replace it with the sum of the squares of its decimal digits. A number is **happy** if this process reaches `1`, where it stays. Otherwise, it eventually repeats in a cycle that does not contain `1`.

Return `True` if `n` is happy and `False` otherwise.

### Constraints

- `1 <= n <= 2**31 - 1` (`2147483647`).
- Zero and negative inputs are outside the problem's contract.

### Published examples

| Input | Output |
| --- | --- |
| `n = 19` | `True` |
| `n = 2` | `False` |

For `19`, the transformations are:

- `1² + 9² = 82`
- `8² + 2² = 68`
- `6² + 8² = 100`
- `1² + 0² + 0² = 1`

For `2`, the process never reaches `1`.

### Python API

```python
class Solution:
    def isHappy(self, n: int) -> bool:
        pass
```

The input is an ordinary Python integer; the result must be a Boolean. No additional imports, structural types, or fixtures are required.

The statement, difficulty, examples, constraints, and Python signature were verified against the [LeetCode Wiki mirror](https://github.com/doocs/leetcode/blob/main/solution/0200-0299/0202.Happy%20Number/README_EN.md) and the [LeetCode.ca mirror](https://leetcode.ca/2016-06-19-202-Happy-Number/). Direct access to the canonical page returned HTTP 403.

## Run tests

From `python/0202-happy-number/`:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory, not the repository root, to avoid cross-problem `solution` import collisions.

**The practice method in `solution.py` intentionally contains only `pass`.** It returns `None`, so the tests will fail on Boolean-result assertions until you implement it. Tests are not skipped or marked as expected failures.

The 14 named cases cover both published examples, the minimum input, a happy single digit, an unhappy cycle, immediate success, the largest valid power of ten, internal zeros, squaring rather than summing digits, repeated digits with both outcomes, longer successful chains, a large happy input, and the maximum input. Each case uses a fresh `Solution` instance and asserts the exact Boolean result.

---

## Standard solution

**Spoilers below.** The complete implementation is a drop-in replacement for `solution.py`; the practice source contains no algorithm.

Use Floyd's cycle detection on the sequence of digit-square sums. A slow pointer advances by one transformation and a fast pointer by two. Start the fast pointer one step ahead, then advance both until they meet. Return whether the meeting value is `1`.

The transformation is deterministic. For the documented inputs, there are at most ten digits, so the first transformation produces a value at most `10 * 9² = 810`. Every subsequent value remains in a finite range: a value at most `810` has at most three digits and transforms to at most `243`. Therefore the sequence must eventually cycle. Floyd's pointers meet in that cycle. If the sequence reaches `1`, its cycle is the fixed point `1`, so they meet there; otherwise they meet in a cycle not containing `1`. This also handles an initial input of `1` correctly.

```python
class Solution:
    def isHappy(self, n: int) -> bool:
        def digit_square_sum(value: int) -> int:
            total = 0
            while value:
                value, digit = divmod(value, 10)
                total += digit * digit
            return total

        slow = n
        fast = digit_square_sum(n)
        while slow != fast:
            slow = digit_square_sum(slow)
            fast = digit_square_sum(digit_square_sum(fast))
        return slow == 1
```

### Complexity

Let `d` be the number of digits in the original input and `t` the number of pointer iterations until they meet. Time is `O(d + t)` for these constraints: the initial transformation scans `d` digits, and later transformations scan at most three. The finite range bounds `t` by a constant independent of the input, giving `O(d)` time, commonly written `O(log n)` (with constant work for `n = 1`).

Auxiliary space is `O(1)` under the bounded-integer constraints: only the pointers and digit-sum temporaries are stored. The Boolean output also uses `O(1)` space. No sorting or recursion is used. Python integers are immutable; the input is not mutated.
