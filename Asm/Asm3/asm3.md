# CSCI3100: Software Engineering

## Assignment 3

### 1 Git Usage Practices

You are Ada Wong. Employed by Umbrello Corporation, you are no stranger to the shadows.
Your reputation as a skilled operative precedes you, and tonight, you have a mission that
requires all your cunning and expertise. The target: a highly classified Git repository containing 
the name of a rogue agent who has gone off the grid. This agent possesses information
that could jeopardize Umbrello’s operations, and it’s your job to retrieve it. Here are the
instructions you have received from Wesker, your enigmatic superior, to deal with the repo:


1. Clone the repository from the **original repo** : https://github.com/tklam/silent_hill_csci3100.
2. Identify the first commit of **branch**.
3. Merge the first commit of **branch1** into **master**.
4. Merge **branch2** into **master**.
5. Merge **branch3** into **master**.
6. Merge **branch4** into **master**.
7. Merge **branch5** into **master**.
8. Uncover the secret by executing cat file1.txt file2.txt file3.txt. The name of the rogue agent is shown on the 3rd line on the screen.

As you slip into the dimly lit server room, you pause, recalling a lesson from Wesker. “Ada,”
he had once said, “merge conflicts arise when two branches have changes that overlap in a way
that Git cannot automatically resolve. It’s a test of your skills. It’s a common issue when
multiple developers work on the same codebase, and now it’s your turn to resolve it. You must
analyse the differences and decide which path to take: choose the content of the appropriate
branch, or merge the conflicting content of both branches in some way...”

#### 1.1 Rule for resolving merge conflicts in this mission:
For each position with conflicting content, one branch must contain a visible character
while the other branch must have a space. Select the visible character to use.

Consider the following example, in which spaces are shown as “_“, showing the file content of
the same file in two branches: 

Branch A:
```
Hello_World
This_is_Ada_____
```

Branch B:
```
Hello_World
This_is_____Wong
```

When attempting to merge these branches, a conflict arises in the second line. The conflict
might look like this:

```
<<<<<< HEAD
Hello_World
This_is_Ada_____
=======
Hello_World
This_is_____Wong
>>>>>>> branch-b
```

To resolve the conflict, combine the content from both branches, ensuring that for every posi-
tion with conflicting content, one branch has a visible character while the other has a space.
Let’s choose the visible character:
Resolved Content:

```
Hello_World
This_is_Ada_Wong
```

### 2. Question (25 marks if your pull request can be merged successfully and the content can be decrypted, 0 otherwise):

1. Fork the original repo in GitHub (so you need to open an account in GitHub if you haven’t yet got one).
2. Clone **your forked repo** into your local machine. Work in your own forked repo on your local machine.
3. Figure out the name of the rogue agent according to Wesker’s instructions.
4. You may want to verify the merges by checking whether the **commit graph** has the
    correct nodes and edges:
    ```
    git log --all--decorate --oneline--graph
    ```
5. Add a new branch, add a new file, and create a pull request :
5.1 Create a branch based on **branch5** and call it **feature/reveal_secret**.
5.2 Visit an online encryption and decryption tool, use the rogue agent’s name as the
    key to decrypt the following text (in one single line):
    ```
    tY49u2sNrKcWw1OF2MZ/+Gw1TFDHTXbOj/b70idwT6/X5aXtTvTKSl9mbZ/
    +03WKkco1tlHlqaEbufmsv7XHkYzjB5J5yCmzCUxONwxXy/prQRLUYPJjru
    eElMq4XvxH2CV9haUNPZ392ICfjCxHGKMfG8Jq/Zmuha5UP3eLZCHXSielJ
    UI7CMOWL6A5S8W/6fjWPUSvq9Q/5/pAQK9r9w==
    ```
5.3 In the **Text Encryption** box of the online encryption and decryption tool, create the following content:
     ```
     <decryption result of the previous step>
     <your student ID>
     ```
     where <decryption result of the previous step> and <your student ID> are placeholders that you need to fill. 
     For example, if the decryption result is Hello World, and if your student ID is 1234567890, the content of the file will be:
      ```
     Hello World
     1234567890
     ```
5.4 Check **Encrypt with a custom secret key** , and provide **your own passphrase** to obtain the encryption result.
5.5 Create a new file in your branch **feature/reveal_secret**, call it Iknowyou.txt. Put the **encryption result** as the content of this file.
5.6.Add Iknowyou.txt to the staging area. Make a commit with an appropriate commit message
5.7. Push your new branch to **your forked repo** in GitHub:
       ```
       git push -u origin feature/reveal_secret
       # origin points to your forked repo
       ```
5.8 In **your forked repo in github** , create a **pull request** to ask for merging **fea-ture/reveal_secret** of your repo into **master** of the original repo. 
      Fill the title and description of the pull request appropriately.

6. Write your passphrase in a file called README.md. Do not put this file into the source control.

## 3 Concepts Checklist
Please ensure you are familiar with the following terms related to source control:
- Repo, local repo, remote repo, forked repo
- Clone, fork
- Commit, commit message, commit graph
- Pull, push
- Branch, checkout
- Merge, conflict, resolved conflict
- Staging area

For the concepts we have not practiced in this assignment, please try to do them yourself:
- Pull — For getting updates from others
- Bug fixing via commit graph analysis
- Complete software development workflow

## 4 Submission
1. What to submit:
1.1 Your README.md
1.2 The pull request to the original GitHub repo