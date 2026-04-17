# Day 4 Interview Answers

## When is a class better than a function?
A class is better when you are modeling a real entity that has both state and behavior. In my project, StudentRecord made sense because a student has attributes like name, score, and passed status, and also behavior like generating a summary or converting to a dictionary.

## Why is input validation important?
Input validation prevents bad data from causing silent errors or unreliable behavior. It makes code safer, clearer, and easier to debug.

## Why should tests cover failure cases?
Failure-case tests confirm that the code behaves correctly when inputs are invalid. That makes systems more reliable and helps catch regressions early.