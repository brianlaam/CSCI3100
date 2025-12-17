# CSCI3100: Software Engineering

### Assignment 2

## 1 Software Engineering: Task Management and Resource

## Allocation

### 1.1 Scenario Overview
You are managing a software development project with a team of two developers. The project
consists of four programming tasks (A, B, C, and D) with specific dependencies and coding
requirements. Your goal is to determine the most eﬀicient way to allocate the developers’ time
and resources to complete all tasks while adhering to the constraints provided.

### 1.2 Task Breakdown

- Task A: Requires 500 lines of code.
- Task B: Requires 1000 lines of code.
- Task C: Depends on the completion of Task A and Task B, requiring 500 lines of code.
- Task D: Depends on the completion of Task C, requiring 500 lines of code.

### 1.3 Developer Constraints

- Each developer can write 100 lines of code per day for familiar tasks and 10 lines of code
    per day for unfamiliar tasks.
- A developer requires 2 days to become familiar with a new task.
- Developers cannot multi-task; they focus on only one task each day.
- If a task is divided among developers, their coding speed is reduced by 20%.

### 1.4 Questions:

(Answer in approximately 1-2 sentences with reasonable content for 5 marks, unless otherwise
specified)

1. Given the dependencies, how will you allocate tasks between the two developers to min-
    imize the overall project timeline?
(30 marks for the strategy that requires the minimum number of days; other suboptimal
strategies receive marks according to this formula: \frac{minimum number of days}{your answer+1} \times 30)

Please use the following tabular format for your answer; some cells are filled in just as
examples. For each cell, the value is in the form Task Name(Lines of code done
for this task). For example,A(10)represents that the task done by the developer is A,
and 10 lines of code were written on that day.

```
Developer Day 1 Day 2 ... Day n
Developer 1 A(10) B(10) ... D(100)
Developer 2 B(10) A(10) ...
```
2.What is the minimum number of days required for the project according to your strategy?
(5 marks)
3. How did you prove that your strategy is the best? (5 marks)
4. Please suggest a reason why two developers working on the same task would have their
    coding speed reduced by 20%. (5 marks)
5. Please suggest a software development process model that works for this scenario. (5
    marks)
6. Do you think “lines of code” alone is a good estimate of “how long a task will
    take”/“development progress”/“developer productivity”? (5 marks)
7. Further reading regarding software development time estimation: «Software Estimation:
    Demystifying the Black Art (Developer Best Practices)» by Steve McConnell (available
    in CUHK lib)

## 2 Submission
- Write your answers in an ASCII text file called README.md.