# CSCI3100: Software Engineering: Assignment 2

## Question 1: Project Timeline

```
| Developer   | Day 1  | Day 2  | Day 3   | Day 4   | Day 5   | Day 6   | Day 7   | Day 8     | Day 9     | Day 10    | Day 11    | Day 12    | Day 13    | Day 14    | Day 15   | Day 16   | Day 17    | Day 18    | Day 19    | Day 20    | Day 21    |
|-------------|--------|--------|---------|---------|---------|---------|---------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|----------|----------|-----------|-----------|-----------|-----------|-----------|
| Developer 1 | A(10)  | A(10)  | A(100)  | A(100)  | A(100)  | A(100)  | A(80)   | B(8)      | B(8)      | B(80)     | B(80)     | C(8)      | C(8)      | C(80)     | C(80)    | C(80)    | D(8)      | D(8)      | D(80)     | D(80)     | D(80)     |
| Developer 2 | B(10)  | B(10)  | B(100)  | B(100)  | B(100)  | B(100)  | B(100)  | B(80)     | B(80)     | B(80)     | B(80)     | C(8)      | C(8)      | C(80)     | C(80)    | C(80)    | D(8)      | D(8)      | D(80)     | D(80)     | D(80)     |
```

**Explanation:**
- Days 1–2: Dev1 and Dev2 spend the two days to become familiar to Task A and Task B respectively, each producing 10 LOC/day.
- Days 3-6: Dev1 and Dev2 both produce 100 LOC/day for Task A and Task B respectively.
- Day 7: Dev1 finishes Task A and Dev2 produces 100 LOC for Task B.
- Day 8-10: Dev1 uses first 2 days to become familiar to Task B and produce 80 LOC/day afterwards, while Dev2 produces 80 LOC/day.
- Day 11: Both dev write 80 LOC and Task B is finished.
- Day 12-13: Both dev are getting familiar to Task C, producing 8 LOC/day.
- Day 14-15: Both dev working on Task C, producing 80 LOC/day.
- Day 16: Both dev write 80 LOC and Task C is finished.
- Day 17-18: Both dev are getting familiar to Task D, producing 8 LOC/day.
- Day 19-20: Both dev working on Task D, producing 80 LOC/day.
- Day 21: Both dev write 80 LOC and Task D is finished.

## Question 2: Minimum Number of Days
The minimum number of days required is 21 days.

## Question 3: Proof of Optimal Strategy

The strategy can be proved to be optimal by analyzing all possible task allocations:

- **Finish A and B first**: Task A and Task B are prerequisites for Task C, so they have to be finished first.
- **Parallel execution of A and B**: Since A and B have no prerequisites, they can be done in parallel, minimizing the time to start C. If both developers worked on Task A or Task B first, the other task would be delayed. Also, Dev1 has to help Dev2 for Task B to speed up the development.
- **Finish C before D**: Task C is the prerequisite for Task D, so it has to be finsihed first. Meanwhile, both developers working on Task C can speed up the development by one

## Question 4: Reasons for 20% Speed Reduction for Shared Tasks

The 20% coding speed reduction when two developers work on the same task occurs due to following reasons:

- **Extra Communication**: Developers need to constantly communicate about different development delements, such as code structure, design decisions, and integration points
- **Code integration conflicts**: Merge conflicts may occur when the developers try to combine their code that they wrote seprately, so it requries extra time for code review and integration.
- **Context switching**: Extra time for code reading and comprehension is needed since developers have to understand the code changes by each other.
- **Coordination meetings**: Extra time is needed for regular meetings for updates and plannig sessions.
- **Duplicated efforts**: Time may be used to solve the same problem and both developers may spend time to write code for the same function. 

## Question 5: Suitable Software Development Process Model

**Waterfall Model** is suggested in this scenario, because:

- **Clear dependencies**: The tasks have well-defined dependencies (A,B → C → D) that align with the sequential phases of the waterfall model
- **Predictable scope**: The requirements are clearly defined with specific line-of-code targets
- **Stable requirements**: The task breakdown is unlikely to change, which is suitable for the rigid structure of the waterfall model
- **Resource optimization**: The model allows for optimal resource allocation without the complexity of agile process
-  **Sequential phases**: The sequential phases( Requirements → Design → Implementation → Testing → Deployment) of the waterfall model can be mapped well to the task dependencies.

## Question 6: Lines of Code as Progress Metric

**No, lines of code alone is not a good estimate** for development progress or developer productivity, because:

- **Quality vs. quantity**: Well-written and efficient code may have fewer lines but it has higher value than verbose and inefficient code.
- **Complexity variation**: Different tasks have different complexity levels. For example, 100 lines of algorithm implementation may require more time than 100 lines of simple CRUD operations.
- **Non-coding activities**: Developers may spend tiem on design, debugging, testing and documentation that don't produce lines of code.
- **Code reuse**: Using libraries and frameworks mat reduce lines written but does not reflect reduced effort
- **Refactoring and optimization**: Developers may reduce lines of code while improving functionality and performance which cannot be reflected by the lines of code
- **Technology differences**: Different programming languages and frameworks have varying verbosity levels