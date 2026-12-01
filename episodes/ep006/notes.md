# EP006 · Commit and review a change on a Git branch

The learner checked the branch, created a local practice branch, reviewed the diff, staged the file, made a commit, and reviewed it with `git show`. The assistant added and tested a one-line help description in the EP005 ticket CLI.

## Commands used

```bash
git status --short --branch
git switch -c ep006/git-practice
git diff -- episodes/ep005/import_tickets.py
git add -- episodes/ep005/import_tickets.py
git commit -m "Describe the ticket import command"
git show
git switch main
```

Before committing, the diff showed the old and new lines. After committing, `git show` confirmed that only the help description changed.

The learner chose to leave the commit on the local practice branch. Switching back to `main` changes the current branch. Bringing the change into `main` requires an explicit merge. Publishing a local branch or commit to GitHub is a separate step.
