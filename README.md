# CISC 121 — Assignment 2: Sorting and Searching Algorithms

Python solutions and handwritten pseudocode for five Codility problems.

## Solutions

| Problem | Approach | Worst-case time | Auxiliary space |
| --- | --- | --- | --- |
| [Distinct](./01_Distinct) | Sort the array and count transitions between unequal adjacent elements. | O(n log n) | O(n) |
| [MaxProductOfThree](./02_MaxProductOfThree) | Sort the array and compare the product of the three largest elements with the product of the two smallest and the largest. | O(n log n) | O(n) |
| [Triangle](./03_Triangle) | Sort the array and check consecutive triplets for the triangle inequality. | O(n log n) | O(n) |
| [AbsDistinct](./04_AbsDistinct) | Use two pointers on the already sorted array, counting the largest remaining absolute value and skipping duplicates. | O(n) | O(1) |
| [MinAbsSumOfTwo](./05_MinAbsSumOfTwo) | Sort the array, then move two pointers according to the sign of their sum while tracking the smallest absolute sum. Equal indices are allowed. | O(n log n) | O(n) |

Complexities use n = input length and include Python sorting workspace. AbsDistinct requires sorted input.

## Repository structure

```text
01_Distinct/
    Distinct Pseudocode.png
    Distinct.py
02_MaxProductOfThree/
    MaxProductOfThree Pseudocode.png
    MaxProductOfThree.py
03_Triangle/
    Triangle Pseudocode.png
    Triangle.py
04_AbsDistinct/
    AbsDistinct Pseudocode.png
    AbsDistinct.py
05_MinAbsSumOfTwo/
    MinAbsSumOfTwo .py
    MinAbsSumOfTwo Pseudocode.png
README.md
```

## Running the solutions

Each Python file defines `solution(A)`. Run with Python 3 by importing the function or pasting the code into the corresponding Codility task. The files do not contain a command-line test runner. For example:

```bash
cd 01_Distinct
python -c "from Distinct import solution; print(solution([2, 1, 1, 3]))"
```

Expected output: `3`.

## References and AI acknowledgement

- [Codility: Sorting](https://app.codility.com/programmers/lessons/6-sorting/)
- [Codility: Caterpillar Method](https://app.codility.com/programmers/lessons/15-caterpillar_method/)
- OpenAI. (2026). ChatGPT [AI assistant]. Used for README preparation, algorithm analysis, and report assembly; the original Python solutions and handwritten pseudocode were completed independently, as reported by the student.
- AI conversation: [Insert shared link to this ChatGPT conversation before submission]
