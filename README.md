Monthly Report Feature – Git Workflow Lab

Objective:
To practice version control operations such as branching, committing, merging, tagging, and documenting a feature development workflow using Git.

I. Git Operations Used:
git init – to initialize a new repository
git checkout -b feature/monthly-report – to create and switch to a new branch
git add and git commit – to add and save changes
git merge feature/monthly-report – to merge the feature branch into main
git tag v2.0 – to tag the final version
git log --oneline --graph --all – to view commit history visually

II. Branch Structure and Merge Strategy:
There are two branches in the repository:
main – the stable branch
feature/monthly-report – the development branch where the new feature was implemented

A feature branching model was used.
After development and review, the feature branch was merged into the main branch using a fast-forward merge.

III. Screenshot:
A screenshot of the output of the command git log --oneline --graph --all is attached below.
(File name: git_online_graph.png)

IV. Summary of What I Learned:

How to create and switch between branches in Git
How to make multiple commits for step-by-step development
How to merge a feature branch into the main branch
How to tag a version release
How to document Git operations and view commit history

Final Version: v2.0
Experiment Completed Successfully.