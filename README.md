Description:

This program calculates the optimal breakdown of a given amount of money into the smallest number of banknotes and coins.
It uses a simple algorithm to determine how many 50€, 20€, 10€, 5€, 2€, and 1€ units are needed.

How it works?

The user enters an amount (integer).
The program then:

Takes the largest possible denomination
Calculates how many times it fits into the amount
Computes the remaining value
Repeats the process for smaller denominations

This approach is based on a greedy algorithm.

Example:

Input=

137

Output=

50€ Scheine: 2
20€ Scheine: 1
10€ Scheine: 1
5€ Scheine: 1
2€ Münzen: 1
1€ Münzen: 0

Technologies:
Python 3

Concepts used:

-Integer division (//)
-Modulo (%)
-Conditional statements (if)

Author:
Gérardp



