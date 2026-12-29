# Require a review record before a commit

Suppose a reviewer approves a contact form. You then stage a change to its submit button. This check blocks a commit until someone reviews the new snapshot. Git calls that snapshot a *tree*. It includes every staged path, including newly staged files.

The checks are optional for each project. Fury still follows the approval and review rules when they're off. The script checks a record against a tree ID. It cannot authenticate a reviewer, run your test suite, detect secrets, or verify that someone actually approved a risk. Anyone who can change the record or skip the hook can bypass a local check.

## Try it by hand

Use Python 3.9 or newer and Git. From your project root, make sure you have the trusted copies of `checks/review.py` and `checks/pre-commit` from this repository. Keep the record out of version control.

1. Stage the intended changes. Check `git diff --cached`. Make sure the testers and reviewers see exactly that snapshot, including the staged versions of partially staged files.
2. Print the pending record and the path where it belongs.

   ```sh
   python3 checks/review.py --template
   git rev-parse --git-path avengers-review.json
   ```

3. Save the JSON at the printed path. Keep the generated tree ID. After the test suite passes and the independent reviewers report back, enter each result. Leave any incomplete result as `pending`. For example, a successful record looks like this.

   ```json
   {
     "tree": "replace with the generated tree ID",
     "security": "passed",
     "tests": "passed",
     "final_review": "passed",
     "accepted_risks": []
   }
   ```

4. Run `python3 checks/review.py`. A match prints the tree ID and exits with zero. A missing record, changed tree, or unfinished review exits with a nonzero status. If the tree changes, rerun the affected checks and obtain fresh review of the new snapshot before recording the results. Never copy an old verdict onto a new tree without review.

If Captain America completes the review and the user explicitly accepts each remaining blocking risk, set `security` to `accepted`. In `accepted_risks`, include one entry per finding, for example `{"finding":"SEC-12","user_approval":"Project decision 12"}`. Use real references that reviewers can verify. A missing reviewer cannot be replaced with a risk acceptance.

## Enable the local hook

Check `git config --get core.hooksPath` first. If it prints a path, use your existing hook manager. If there is already a pre-commit hook, keep it and add `python3 -I /trusted/checks/review.py || exit 1` (using your own protected path) to its shell script before it exits successfully.

For the default Git hooks directory on macOS or Linux, run this from the project root. It skips an existing hook or symlink.

```sh
hook=$(git rev-parse --git-path hooks/pre-commit) &&
  checker=$(git rev-parse --git-path hooks/avengers-review.py) &&
  test ! -e "$checker" && test ! -L "$checker" &&
  test ! -e "$hook" && test ! -L "$hook" &&
  mkdir -p "$(dirname "$hook")" &&
  cp -n checks/review.py "$checker" &&
  cp -n checks/pre-commit "$hook" &&
  chmod +x "$hook"
```

On the next commit, an incomplete record will block Git. To disable the hook, remove only the two copies you installed after checking they still match `checks/pre-commit` and `checks/review.py`. If you edited an existing hook, undo that line only.

## Add a CI job

Check out the exact commit intended for release. Run the actual project tests and any required scanners separately. Obtain the review record from a trusted review process outside the proposed change. Run a protected copy of the checker in the checkout, as shown below.

```sh
python3 -I /trusted/checks/review.py --ci /trusted/review.json
```

Replace both paths with your CI runner's protected paths. The command compares the record to the tree in HEAD. A merge commit can have a different tree than the branch that was reviewed. Review the actual release tree if they differ. Require the job to pass before merging or deploying. To roll back this integration, remove that requirement and the job together.

Do not give an untrusted pull request permission to write its own evidence, supply the checker, or modify the required workflow. Keep CI disabled until you have a trusted source for the evidence.
