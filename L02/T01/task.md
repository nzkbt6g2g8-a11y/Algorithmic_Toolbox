# Programming Challenge: Sum of Two Digits

<center><img src="logo.png" height="200px"></center>

## Implementing a Solution
Implement the `compute_sum` function that takes two digits (that is,
integers in the range from 0 to 9) and returns the sum of these two digits.

We start from this ridiculously simple problem to show you the
pipeline of designing an algorithm,
implementing it, testing and debugging your program.

For this trivial problem, we will skip “Designing an algorithm” and "Implementing"
steps and will move to testing.

## Testing
Switch to the file `sum_of_two_digits_unit_tests.py`.
It contains unit tests for your implementation. If
you haven't heard about unit testing before, we
encourage you to read about it in 
<a href="https://docs.python.org/3/library/unittest.html">this official 
doc article</a>
or to take a short course here, in PyCharm
(through File -> Learn and Teach -> Browse Courses).

For this starting programming challenge, we've already
implemented everything for you. Press the blue `Check`
button at the bottom of the theory section, to run the
tests and make sure that all tests pass successfully.

<img src="images/check.gif" width="800">

In this challenge, the space of all possible inputs
is so small that it is possible to check just all possible
test cases: the `test_all_inputs` method goes through all
pairs $0 \le a, b \le 9$.

<div class='hint'>Just type "first_digit + second_digit"</div>
