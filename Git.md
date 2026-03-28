# Git & GitHub Practice Guide

> A hands-on guide to Git/GitHub fundamentals, authentication, workflows, and a 7-day daily practice plan for building muscle memory.

---

## Table of Contents

1. [Core Concepts](#core-concepts)
2. [Initial Setup](#initial-setup)
3. [Authentication with Tokens](#authentication-with-tokens)
4. [Essential Commands](#essential-commands)
5. [Pushing & Pulling](#pushing--pulling)
6. [Branching & Merging](#branching--merging)
7. [Best Practices](#best-practices)
8. [Common Scenarios & Fixes](#common-scenarios--fixes)
9. [7-Day Daily Practice Plan](#7-day-daily-practice-plan)
10. [Quick Reference Cheat Sheet](#quick-reference-cheat-sheet)

---

## Core Concepts

```
Working Directory  →  Staging Area  →  Local Repository  →  Remote Repository
    (your files)       (git add)        (git commit)         (git push)
```

| Term | What It Means |
|------|--------------|
| **Repository (repo)** | A folder tracked by Git — contains your code + full history |
| **Commit** | A snapshot of your staged changes with a message |
| **Branch** | An independent line of development |
| **Remote** | A copy of your repo hosted somewhere (GitHub) |
| **Origin** | The default name for your remote repository |
| **HEAD** | A pointer to your current commit/branch |
| **Clone** | Download a full copy of a remote repo |
| **Fork** | Your own copy of someone else's repo on GitHub |

---

## Initial Setup

### First-Time Git Configuration

```bash
# Set your identity (used in every commit)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Set default branch name to 'main'
git config --global init.defaultBranch main

# Set default editor (choose one)
git config --global core.editor "code --wait"   # VS Code
git config --global core.editor "nano"           # Nano

# Enable colorful output
git config --global color.ui auto

# Verify your settings
git config --list
```

### Creating a New Repository

```bash
# Option A: Start a new local repo
mkdir my-project && cd my-project
git init

# Option B: Clone an existing repo from GitHub
git clone https://github.com/username/repo-name.git
cd repo-name
```

### Connecting a Local Repo to GitHub

```bash
# 1. Create a new repo on GitHub (DO NOT initialize with README)
# 2. Link your local repo to GitHub:
git remote add origin https://github.com/username/repo-name.git

# 3. Verify the remote
git remote -v

# 4. Push your first commit
git add .
git commit -m "Initial commit"
git push -u origin main
```

> **The `-u` flag** sets `origin main` as the default upstream, so future pushes only need `git push`.

---

## Authentication with Tokens

GitHub no longer accepts passwords for Git operations over HTTPS. You need a **Personal Access Token (PAT)**.

### Creating a Personal Access Token

1. Go to **GitHub.com** → Click your profile picture → **Settings**
2. Scroll down to **Developer settings** (bottom of left sidebar)
3. Click **Personal access tokens** → **Tokens (classic)**
4. Click **Generate new token** → **Generate new token (classic)**
5. Configure the token:

| Setting | Recommended Value |
|---------|------------------|
| **Note** | Descriptive name (e.g., "Linux laptop dev") |
| **Expiration** | 90 days (balance security vs convenience) |
| **Scopes** | See below |

#### Recommended Token Scopes

| Scope | What It Allows | You Need It For |
|-------|---------------|-----------------|
| `repo` | Full control of private repos | Pushing, pulling, cloning private repos |
| `workflow` | Update GitHub Actions workflows | If you use CI/CD |
| `read:org` | Read org membership | If you work with organizations |
| `gist` | Create gists | Sharing code snippets |

**For basic push/pull, select `repo` only.**

6. Click **Generate token**
7. **Copy the token immediately** — you won't see it again!

### Using Your Token

#### Method 1: Store in Git Credential Helper (Recommended)

```bash
# Store credentials so you don't retype the token every time
git config --global credential.helper store
```

Next time Git asks for a password, paste your **token** instead. It will be saved in `~/.git-credentials`.

> **Security note:** `credential.helper store` saves tokens in plain text. For better security on shared machines, use `credential.helper cache` which stores in memory for a limited time:
> ```bash
> git config --global credential.helper 'cache --timeout=3600'  # 1 hour
> ```

#### Method 2: Include Token in Remote URL

```bash
git remote set-url origin https://<TOKEN>@github.com/username/repo-name.git
```

> **Not recommended** for shared machines — the token is visible in `.git/config`.

#### Method 3: SSH Keys (Alternative to Tokens)

```bash
# 1. Generate an SSH key
ssh-keygen -t ed25519 -C "your.email@example.com"

# 2. Start the SSH agent and add your key
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# 3. Copy the public key
cat ~/.ssh/id_ed25519.pub
# Copy the output

# 4. Add to GitHub: Settings → SSH and GPG keys → New SSH key

# 5. Test the connection
ssh -T git@github.com

# 6. Use SSH URLs instead of HTTPS
git remote set-url origin git@github.com:username/repo-name.git
```

### Token Troubleshooting

| Problem | Solution |
|---------|----------|
| "Authentication failed" | Token may be expired — generate a new one |
| "Permission denied" | Check token scopes — ensure `repo` is selected |
| Token keeps being asked | Set up `credential.helper store` or `cache` |
| Need to update stored token | Delete `~/.git-credentials` and re-authenticate |
| "remote: Repository not found" | Token may lack `repo` scope, or wrong username |

---

## Essential Commands

### The Basic Workflow

```bash
# 1. Check what's changed
git status

# 2. See the actual changes
git diff

# 3. Stage specific files
git add filename.py

# Or stage everything
git add .

# 4. Commit with a message
git commit -m "Add user login feature"

# 5. Push to GitHub
git push
```

### Viewing History

```bash
# Show commit history
git log

# Compact one-line history
git log --oneline

# Show history with a graph
git log --oneline --graph --all

# Show what changed in each commit
git log -p

# Show last 5 commits
git log -5
```

### Undoing Things

```bash
# Unstage a file (keep changes in working directory)
git restore --staged filename.py

# Discard changes in working directory (CAREFUL — cannot undo)
git restore filename.py

# Amend the last commit message (only if NOT pushed yet)
git commit --amend -m "Better commit message"

# Undo the last commit but keep changes staged
git reset --soft HEAD~1

# Undo the last commit and unstage changes (keep files)
git reset HEAD~1

# Undo the last commit and discard all changes (DESTRUCTIVE)
git reset --hard HEAD~1
```

> **Rule of thumb:** Never use `--hard` on commits you've already pushed unless you know what you're doing.

---

## Pushing & Pulling

### Pushing

```bash
# Push current branch to its upstream
git push

# Push and set upstream (first push of a new branch)
git push -u origin branch-name

# Push a specific branch
git push origin branch-name

# Push all branches
git push --all origin

# Push tags
git push --tags
```

### Pulling

```bash
# Pull = Fetch + Merge
git pull

# Pull from a specific remote/branch
git pull origin main

# Pull with rebase instead of merge (cleaner history)
git pull --rebase origin main
```

### Fetch vs Pull

```bash
# Fetch: download changes but DON'T merge
git fetch origin

# See what changed on remote
git log HEAD..origin/main --oneline

# Then merge manually when ready
git merge origin/main
```

| Command | Downloads Changes | Merges Into Your Branch |
|---------|:-:|:-:|
| `git fetch` | Yes | No |
| `git pull` | Yes | Yes |

### Push/Pull Workflow

```
You:    edit → add → commit → push ↗
                                      GitHub (origin/main)
Others: pull ↙ ← ← ← ← ← ← ← ← ←
```

### Handling Push Rejections

```bash
# If your push is rejected because remote has new commits:

# Option A: Pull and merge
git pull origin main
# Fix any merge conflicts if they appear
git push

# Option B: Pull with rebase (cleaner)
git pull --rebase origin main
# Fix any conflicts, then:
git rebase --continue
git push
```

---

## Branching & Merging

### Branch Commands

```bash
# List all local branches
git branch

# List all branches (local + remote)
git branch -a

# Create a new branch
git branch feature-login

# Switch to a branch
git checkout feature-login
# Or the modern way:
git switch feature-login

# Create AND switch in one command
git checkout -b feature-login
# Or:
git switch -c feature-login

# Delete a branch (after merging)
git branch -d feature-login

# Force delete (unmerged branch)
git branch -D feature-login

# Rename current branch
git branch -m new-name
```

### Merging

```bash
# 1. Switch to the target branch (usually main)
git switch main

# 2. Merge the feature branch in
git merge feature-login

# 3. Delete the feature branch (cleanup)
git branch -d feature-login

# 4. Push the updated main
git push
```

### Resolving Merge Conflicts

When Git can't auto-merge, files will contain conflict markers:

```
<<<<<<< HEAD
Your changes on main
=======
Changes from the feature branch
>>>>>>> feature-login
```

**Steps to resolve:**

```bash
# 1. Open the conflicted file and choose which changes to keep
#    (remove the <<<, ===, >>> markers)

# 2. Stage the resolved file
git add filename.py

# 3. Complete the merge
git commit -m "Resolve merge conflict in filename.py"
```

---

## Best Practices

### Commit Messages

**Format:**
```
type: short description (50 chars or less)

Optional longer description explaining WHY, not WHAT.
The code shows what changed; the message explains why.
```

**Common types:**
| Type | Use For |
|------|---------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation changes |
| `style` | Formatting (no code change) |
| `refactor` | Code restructuring |
| `test` | Adding/updating tests |
| `chore` | Maintenance tasks |

**Good examples:**
```
feat: add user registration form
fix: prevent crash on empty search query
docs: update API endpoint documentation
refactor: extract email validation into utility function
```

**Bad examples:**
```
fixed stuff
update
asdfgh
changes
WIP
```

### Branching Strategy

```
main ──────────────────────────────────── (production-ready)
  │
  ├── feature/user-auth ──── merge ──→
  │
  ├── feature/blog-api ───── merge ──→
  │
  └── fix/login-bug ──────── merge ──→
```

- **`main`** — Always stable and deployable
- **`feature/*`** — New features (branch from main)
- **`fix/*`** — Bug fixes (branch from main)
- Keep branches short-lived — merge within days, not weeks

### .gitignore

Create a `.gitignore` file **before your first commit**:

```gitignore
# Python
__pycache__/
*.py[cod]
*.egg-info/
dist/
build/

# Virtual environments
venv/
env/
.venv/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Environment variables (NEVER commit secrets)
.env
*.env

# OS files
.DS_Store
Thumbs.db

# Django specific
*.sqlite3
media/
staticfiles/
```

### Security Rules

| Rule | Why |
|------|-----|
| **Never commit secrets** | API keys, passwords, tokens in Git history are permanent |
| **Use `.env` files + `.gitignore`** | Keep secrets out of version control |
| **Set token expiration dates** | Limits damage if a token is leaked |
| **Use minimal token scopes** | Only grant permissions you actually need |
| **Rotate tokens regularly** | Replace tokens every 60-90 days |
| **Review before pushing** | `git diff --staged` to see exactly what you're pushing |

### General Best Practices

1. **Commit often, push regularly** — Small, focused commits are easier to review and revert
2. **Pull before you push** — Always `git pull` before `git push` to avoid conflicts
3. **One feature per branch** — Don't mix unrelated changes
4. **Write meaningful commit messages** — Future you will be grateful
5. **Don't commit generated files** — Use `.gitignore` for build artifacts, dependencies, etc.
6. **Review your changes** — Use `git diff` and `git status` before committing
7. **Keep main clean** — Never commit directly to main on team projects
8. **Use `git stash` for interruptions** — Save work-in-progress without committing

---

## Common Scenarios & Fixes

### "I committed to the wrong branch"

```bash
# Move the last commit to the correct branch
git log --oneline -1          # Note the commit hash
git reset HEAD~1              # Undo commit (keeps changes)
git switch correct-branch
git add .
git commit -m "Your message"
```

### "I need to save my work but I'm not ready to commit"

```bash
# Stash your changes
git stash

# Do other work, switch branches, etc.

# Bring your changes back
git stash pop

# List all stashes
git stash list

# Apply a specific stash
git stash apply stash@{0}
```

### "I accidentally committed a secret/password"

```bash
# If NOT pushed yet:
git reset HEAD~1              # Undo the commit
# Remove the secret from the file
# Add to .gitignore
git add .
git commit -m "Remove sensitive data"

# If ALREADY pushed:
# The secret is compromised — revoke/rotate it immediately!
# Then use BFG Repo Cleaner or git filter-branch to remove from history
```

### "I want to see who changed a specific line"

```bash
git blame filename.py
```

### "I want to undo a pushed commit safely"

```bash
# Create a new commit that reverses the changes
git revert <commit-hash>
git push
```

### "I need to update my fork"

```bash
# Add the original repo as upstream (one-time setup)
git remote add upstream https://github.com/original-owner/repo.git

# Fetch and merge upstream changes
git fetch upstream
git merge upstream/main
git push origin main
```

---

## 7-Day Daily Practice Plan

> **Goal:** Build Git muscle memory through daily hands-on practice. Each day takes 30-60 minutes. Use a practice repo created on Day 1.

### Day 1 — Setup & First Commits

**Focus:** `init`, `add`, `commit`, `status`, `log`

```bash
# Morning: Create your practice repo
mkdir git-practice && cd git-practice
git init

# Create a README
echo "# Git Practice Repo" > README.md
echo "Learning Git one day at a time." >> README.md
git add README.md
git commit -m "feat: add README"

# Create a Python file
cat > hello.py << 'EOF'
def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    print(greet("World"))
EOF

git add hello.py
git commit -m "feat: add greeting script"

# Practice checking status between every action
git status
git log --oneline
```

**Afternoon: Connect to GitHub**

```bash
# Create a new repo on GitHub called "git-practice"
git remote add origin https://github.com/YOUR_USERNAME/git-practice.git
git push -u origin main

# Make another change
echo "## Day 1" >> README.md
echo "- Learned init, add, commit, push" >> README.md
git add README.md
git commit -m "docs: add Day 1 notes to README"
git push
```

**Practice exercises:**
- [ ] Run `git status` after every action — notice how the output changes
- [ ] Make 5 separate commits with meaningful messages
- [ ] Use `git log --oneline` to see your history
- [ ] Visit your repo on GitHub and verify everything is there

---

### Day 2 — Staging, Diffing & Undoing

**Focus:** `diff`, `restore`, `reset`, `amend`

```bash
# Create a new file
cat > calculator.py << 'EOF'
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
EOF

# Stage it and commit
git add calculator.py
git commit -m "feat: add calculator with add and subtract"

# Now modify the file
cat >> calculator.py << 'EOF'

def multiply(a, b):
    return a * b
EOF

# See what changed BEFORE staging
git diff

# Stage it
git add calculator.py

# See what's staged (ready to commit)
git diff --staged

# Practice: oops, let's unstage
git restore --staged calculator.py
git status   # file is modified but not staged

# Re-stage and commit
git add calculator.py
git commit -m "feat: add multiply function"

# Amend the message (practice fixing typos)
git commit --amend -m "feat: add multiply function to calculator"

# Check the log — only one commit, with the fixed message
git log --oneline -3

git push
```

**Practice exercises:**
- [ ] Modify a file, use `git diff` to review, then stage it
- [ ] Stage a file, then unstage it with `git restore --staged`
- [ ] Make a commit, then amend the message
- [ ] Use `git diff --staged` to review what you're about to commit
- [ ] Push all your work

---

### Day 3 — Branching & Switching

**Focus:** `branch`, `switch`, `checkout`

```bash
# See current branches
git branch

# Create and switch to a feature branch
git switch -c feature/divide

# Add division function
cat >> calculator.py << 'EOF'

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
EOF

git add calculator.py
git commit -m "feat: add divide function with zero check"

# Switch back to main
git switch main

# Look at calculator.py — divide function is NOT there
cat calculator.py

# Switch back to feature branch — it's back!
git switch feature/divide
cat calculator.py

# Create another branch from main
git switch main
git switch -c feature/power

cat >> calculator.py << 'EOF'

def power(a, b):
    return a ** b
EOF

git add calculator.py
git commit -m "feat: add power function"

# List all branches
git branch

# Switch between branches multiple times to feel the flow
git switch main
git switch feature/divide
git switch feature/power
git switch main

git push
git push origin feature/divide
git push origin feature/power
```

**Practice exercises:**
- [ ] Create 3 different branches with different changes
- [ ] Switch between them and verify files change
- [ ] Push all branches to GitHub
- [ ] List local and remote branches with `git branch -a`
- [ ] Check your repo on GitHub — you should see multiple branches

---

### Day 4 — Merging & Conflict Resolution

**Focus:** `merge`, conflict resolution

```bash
# Merge feature/divide into main
git switch main
git merge feature/divide
git log --oneline -5

# Now merge feature/power — this will CONFLICT!
# (Both branches modified calculator.py)
git merge feature/power

# You'll see a conflict message
git status   # Shows conflicted files

# Open the file and resolve the conflict
# Keep BOTH functions — remove the conflict markers
# (<<<<<<, ======, >>>>>>)

# After resolving:
git add calculator.py
git commit -m "merge: integrate power function, resolve conflict"

# Clean up merged branches
git branch -d feature/divide
git branch -d feature/power

git push
```

**Now practice an intentional conflict:**

```bash
# Create two branches that edit the SAME line
git switch -c edit-a
# Change the greet function in hello.py
sed -i 's/Hello/Hi/' hello.py
git add hello.py
git commit -m "style: change greeting to Hi"

git switch main
git switch -c edit-b
# Change the same line differently
sed -i 's/Hello/Hey/' hello.py
git add hello.py
git commit -m "style: change greeting to Hey"

# Merge edit-a into main
git switch main
git merge edit-a

# Now merge edit-b — CONFLICT!
git merge edit-b

# Resolve it: pick the greeting you prefer
# Edit hello.py, remove conflict markers
git add hello.py
git commit -m "merge: resolve greeting conflict, keep Hey"

git branch -d edit-a
git branch -d edit-b
git push
```

**Practice exercises:**
- [ ] Successfully merge a branch with no conflicts
- [ ] Create and resolve at least 2 merge conflicts
- [ ] Practice reading conflict markers until they feel natural
- [ ] Use `git log --oneline --graph --all` to visualize the merge

---

### Day 5 — Stashing, Reverting & History

**Focus:** `stash`, `revert`, `log`, `blame`

```bash
# Stash practice
echo "work in progress..." >> calculator.py
git stash
git status   # Clean!
cat calculator.py   # WIP line is gone

git stash pop
cat calculator.py   # WIP line is back

# Clean up that WIP
git restore calculator.py

# Create commits to practice reverting
cat > notes.py << 'EOF'
# Project notes
version = "1.0"
EOF
git add notes.py
git commit -m "feat: add project notes"

# "Bad" commit
echo 'debug_mode = True  # OOPS' >> notes.py
git add notes.py
git commit -m "chore: enable debug mode"

# Revert the bad commit safely
git revert HEAD
# This creates a NEW commit that undoes the last one

git log --oneline -5

# Practice blame
git blame calculator.py

# Practice detailed log
git log --oneline --graph --all
git log -p -2   # Show patches for last 2 commits

# Named stash
echo "another experiment" >> hello.py
git stash save "experimental greeting change"
git stash list

echo "different experiment" >> calculator.py
git stash save "calculator experiment"
git stash list   # Two stashes!

# Apply specific stash
git stash apply stash@{1}   # Apply the greeting change
git restore hello.py         # Discard it
git stash drop stash@{1}     # Remove from stash list
git stash pop                 # Apply and remove the other one
git restore calculator.py

git push
```

**Practice exercises:**
- [ ] Stash changes, switch branches, come back, and pop
- [ ] Create a "bad" commit and revert it
- [ ] Use `git blame` on any file
- [ ] Create multiple named stashes and manage them
- [ ] Use `git log` with different flags: `--oneline`, `--graph`, `-p`

---

### Day 6 — Pull Requests & Remote Collaboration

**Focus:** Pull requests, fetch, remote workflow

```bash
# Create a feature branch for a PR
git switch -c feature/modulo

cat >> calculator.py << 'EOF'

def modulo(a, b):
    return a % b
EOF

git add calculator.py
git commit -m "feat: add modulo operation"
git push -u origin feature/modulo
```

**On GitHub:**

1. Go to your repo → you'll see a "Compare & pull request" button
2. Click it → write a description of your changes
3. Create the pull request
4. Review the "Files changed" tab
5. Merge the pull request on GitHub
6. Delete the branch on GitHub

**Back in your terminal:**

```bash
# Pull the merged changes
git switch main
git pull

# Clean up local branch
git branch -d feature/modulo

# Practice fetch vs pull
git switch -c feature/floor-divide

cat >> calculator.py << 'EOF'

def floor_divide(a, b):
    return a // b
EOF

git add calculator.py
git commit -m "feat: add floor division"
git push -u origin feature/floor-divide

# Create and merge another PR on GitHub
# Then:

git switch main
git fetch origin           # Downloads but doesn't merge
git log HEAD..origin/main --oneline   # See what's new
git merge origin/main      # Now merge

git branch -d feature/floor-divide
```

**Practice exercises:**
- [ ] Create and merge 2 pull requests through GitHub
- [ ] Practice the fetch → review → merge workflow
- [ ] Read through the PR diff on GitHub
- [ ] Delete merged branches both locally and on GitHub
- [ ] Verify `git branch -a` shows the correct state

---

### Day 7 — Full Workflow & Review

**Focus:** Complete workflow from scratch, reinforce all skills

```bash
# Start a mini-project from scratch
mkdir ~/git-day7-project && cd ~/git-day7-project
git init

# Create .gitignore FIRST
cat > .gitignore << 'EOF'
__pycache__/
*.pyc
.env
venv/
EOF

git add .gitignore
git commit -m "chore: add .gitignore"

# Create project files
cat > app.py << 'EOF'
from utils import format_name, validate_email

def main():
    name = format_name("john", "doe")
    print(f"Welcome, {name}!")
    
    email = "john@example.com"
    if validate_email(email):
        print(f"Email {email} is valid")

if __name__ == "__main__":
    main()
EOF

cat > utils.py << 'EOF'
def format_name(first, last):
    return f"{first.title()} {last.title()}"

def validate_email(email):
    return "@" in email and "." in email
EOF

git add .
git commit -m "feat: add main app with utilities"

# Push to new GitHub repo
# (Create "git-day7-project" on GitHub first)
git remote add origin https://github.com/YOUR_USERNAME/git-day7-project.git
git push -u origin main

# Feature branch workflow
git switch -c feature/greeting-options

cat >> utils.py << 'EOF'

def greeting(name, style="formal"):
    greetings = {
        "formal": f"Good day, {name}.",
        "casual": f"Hey {name}!",
        "enthusiastic": f"Welcome, {name}! Great to see you!"
    }
    return greetings.get(style, greetings["formal"])
EOF

git add utils.py
git commit -m "feat: add customizable greeting styles"
git push -u origin feature/greeting-options

# Create PR on GitHub, review it, merge it

# Back to main, pull changes
git switch main
git pull

# Another feature
git switch -c fix/email-validation

# Improve email validation
cat > utils.py << 'EOF'
import re

def format_name(first, last):
    return f"{first.title()} {last.title()}"

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def greeting(name, style="formal"):
    greetings = {
        "formal": f"Good day, {name}.",
        "casual": f"Hey {name}!",
        "enthusiastic": f"Welcome, {name}! Great to see you!"
    }
    return greetings.get(style, greetings["formal"])
EOF

git add utils.py
git commit -m "fix: improve email validation with regex"
git push -u origin fix/email-validation

# Create PR, merge, pull
git switch main
git pull

# Review the full history
git log --oneline --graph --all

# Clean up
git branch -d feature/greeting-options
git branch -d fix/email-validation
```

**Day 7 Checklist — Can you do all of these without looking?**
- [ ] Initialize a repo and connect to GitHub
- [ ] Create a `.gitignore` before first commit
- [ ] Make focused commits with good messages
- [ ] Create a branch, make changes, push it
- [ ] Create and merge a pull request
- [ ] Pull changes after a remote merge
- [ ] Resolve a merge conflict
- [ ] Stash and unstash changes
- [ ] Revert a bad commit
- [ ] Use `git log`, `git diff`, `git status` fluently

---

## Quick Reference Cheat Sheet

### Setup & Config
```bash
git config --global user.name "Name"      # Set name
git config --global user.email "email"     # Set email
git config --global credential.helper store # Save token
git init                                    # New repo
git clone <url>                            # Copy a repo
```

### Daily Workflow
```bash
git status                    # What's changed?
git diff                      # See unstaged changes
git add .                     # Stage everything
git add <file>                # Stage specific file
git commit -m "message"       # Commit staged changes
git push                      # Push to remote
git pull                      # Pull from remote
```

### Branching
```bash
git branch                    # List branches
git switch -c <name>          # Create + switch
git switch <name>             # Switch branch
git merge <branch>            # Merge into current
git branch -d <name>          # Delete branch
```

### Undoing
```bash
git restore <file>            # Discard working changes
git restore --staged <file>   # Unstage
git commit --amend            # Fix last commit
git reset HEAD~1              # Undo last commit (keep changes)
git revert <hash>             # Safely undo a pushed commit
git stash / git stash pop     # Temporarily shelve changes
```

### Remote
```bash
git remote -v                 # Show remotes
git remote add origin <url>   # Add remote
git fetch origin              # Download without merge
git pull origin main          # Download and merge
git push -u origin <branch>   # Push + set upstream
```

### Info
```bash
git log --oneline             # Compact history
git log --oneline --graph     # Visual branch history
git blame <file>              # Who changed each line
git diff --staged             # Review staged changes
git branch -a                 # All branches
```

---

**Keep practicing!** After this week, continue by contributing to open-source projects, collaborating on team repos, and exploring advanced topics like rebasing, cherry-picking, and GitHub Actions.
