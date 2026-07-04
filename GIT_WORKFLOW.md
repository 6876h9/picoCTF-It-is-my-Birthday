# GitHub Repository Upload - Exact Commands

## Repository Information

**GitHub Username:** 6876h9  
**Repository Name:** picoCTF-It-is-my-Birthday  
**Repository URL:** https://github.com/6876h9/picoCTF-It-is-my-Birthday  
**Repository Type:** Public

---

## Phase 1: Local Repository Setup

### Step 1.1: Initialize Repository

```bash
# Create project directory
mkdir -p ~/Projects/picoCTF-It-is-my-Birthday
cd ~/Projects/picoCTF-It-is-my-Birthday

# Initialize Git repository
git init
```

**Output:**
```
Initialized empty Git repository in /home/user/Projects/picoCTF-It-is-my-Birthday/.git/
```

### Step 1.2: Configure Git User

```bash
# Set global Git configuration (do once)
git config --global user.name "6876h9"
git config --global user.email "your-email@example.com"

# OR set for this repository only
git config user.name "6876h9"
git config user.email "your-email@example.com"

# Verify configuration
git config --list | grep user
```

**Output:**
```
user.name=6876h9
user.email=your-email@example.com
```

### Step 1.3: Add Project Files

```bash
# Copy all files to repository directory
cp README.md ~/Projects/picoCTF-It-is-my-Birthday/
cp TECHNICAL_ANALYSIS.md ~/Projects/picoCTF-It-is-my-Birthday/
cp SETUP_GUIDE.md ~/Projects/picoCTF-It-is-my-Birthday/
cp GIT_WORKFLOW.md ~/Projects/picoCTF-It-is-my-Birthday/
cp verify_collision.py ~/Projects/picoCTF-It-is-my-Birthday/
cp .gitignore ~/Projects/picoCTF-It-is-my-Birthday/

# Create directories
mkdir -p ~/Projects/picoCTF-It-is-my-Birthday/screenshots
mkdir -p ~/Projects/picoCTF-It-is-my-Birthday/collision_blocks

# Copy screenshots
cp /path/to/challenge_page.png screenshots/
cp /path/to/successful_submission.png screenshots/
cp /path/to/code_analysis.png screenshots/

# Copy collision files (if available)
cp /path/to/pdf_collision_a.pdf collision_blocks/
cp /path/to/pdf_collision_b.pdf collision_blocks/

# Navigate to repository
cd ~/Projects/picoCTF-It-is-my-Birthday/
```

### Step 1.4: Verify File Structure

```bash
# List all files
ls -la

# Tree view (if tree command available)
tree -a -I '.git'

# Or manual directory listing
find . -type f -not -path './.git/*' | sort
```

**Expected Output:**
```
.
├── .gitignore
├── README.md
├── TECHNICAL_ANALYSIS.md
├── SETUP_GUIDE.md
├── GIT_WORKFLOW.md
├── verify_collision.py
├── screenshots/
│   ├── challenge_page.png
│   ├── successful_submission.png
│   └── code_analysis.png
└── collision_blocks/
    ├── pdf_collision_a.pdf
    └── pdf_collision_b.pdf
```

---

## Phase 2: Initial Git Commits

### Step 2.1: Stage All Files

```bash
# Add all files to staging area
git add .

# Verify files are staged
git status
```

**Output:**
```
On branch master

No commits yet

Changes to be committed:
  new file:   .gitignore
  new file:   README.md
  new file:   TECHNICAL_ANALYSIS.md
  new file:   SETUP_GUIDE.md
  new file:   GIT_WORKFLOW.md
  new file:   verify_collision.py
  new file:   screenshots/challenge_page.png
  new file:   screenshots/successful_submission.png
  new file:   screenshots/code_analysis.png
  new file:   collision_blocks/pdf_collision_a.pdf
  new file:   collision_blocks/pdf_collision_b.pdf
```

### Step 2.2: Initial Commit

```bash
# Create initial commit with descriptive message
git commit -m "Initial commit: MD5 collision writeup for picoCTF 'It is my Birthday'

- Add comprehensive README with challenge analysis
- Include technical deep-dive on MD5 and Wang-Yu collision
- Add Python verification script for collision detection
- Include setup guide and GitHub workflow documentation
- Add screenshots and collision block examples"

# Verify commit
git log --oneline
```

**Output:**
```
a1b2c3d (HEAD -> master) Initial commit: MD5 collision writeup for picoCTF 'It is my Birthday'
```

### Step 2.3: Rename Default Branch (Optional but Recommended)

```bash
# Modern GitHub uses 'main' as default, not 'master'
git branch -M main

# Verify
git branch
```

**Output:**
```
* main
```

---

## Phase 3: GitHub Repository Creation

### Step 3.1: Create Repository on GitHub

**Option A: Via GitHub Web Interface**

1. Navigate to https://github.com/new
2. Enter Repository name: `picoCTF-It-is-my-Birthday`
3. Enter Description:
   ```
   Professional writeup of picoCTF "It is my Birthday" challenge
   featuring MD5 hash collision vulnerability analysis, Wang-Yu
   cryptographic technique, Python verification tools, and detailed
   technical documentation for CTF competitors and security learners.
   ```
4. Choose: Public
5. Do NOT initialize with README (we have one)
6. Click "Create repository"

**Option B: Via GitHub CLI**

```bash
# Install GitHub CLI if needed
# Instructions: https://cli.github.com/

# Authenticate
gh auth login

# Create repository
gh repo create picoCTF-It-is-my-Birthday \
  --public \
  --source=. \
  --remote=origin \
  --push \
  --description "Professional writeup of picoCTF 'It is my Birthday' challenge featuring MD5 hash collision vulnerability analysis"
```

### Step 3.2: Note Repository URL

```
https://github.com/6876h9/picoCTF-It-is-my-Birthday.git
```

---

## Phase 4: Connect Local Repository to GitHub

### Step 4.1: Add Remote Repository

```bash
# Add remote origin (replace with your username)
git remote add origin https://github.com/6876h9/picoCTF-It-is-my-Birthday.git

# Verify remote is configured
git remote -v
```

**Output:**
```
origin  https://github.com/6876h9/picoCTF-It-is-my-Birthday.git (fetch)
origin  https://github.com/6876h9/picoCTF-It-is-my-Birthday.git (push)
```

### Step 4.2: Push to GitHub

```bash
# Push to GitHub (will prompt for authentication on first push)
git push -u origin main

# Subsequent pushes only require:
git push
```

**Output:**
```
Enumerating objects: 11, done.
Counting objects: 100% (11/11), done.
Delta compression using up to 8 threads
Compressing objects: 100% (8/8), done.
Writing objects: 100% (11/11), 2.45 MiB | 500 KiB/s, done.
Total 11 (delta 0), reused 0 (delta 0)

* [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

### Step 4.3: Verify Repository on GitHub

Navigate to: https://github.com/6876h9/picoCTF-It-is-my-Birthday

Confirm:
- All files are visible
- README.md displays correctly
- Directory structure is intact

---

## Phase 5: Post-Push Configuration

### Step 5.1: Configure Repository Settings (Optional)

```bash
# GitHub Web Interface Settings:
# 1. Go to Settings tab
# 2. Under "Code and automation" > "Pages"
#    Enable GitHub Pages (optional, for hosting documentation)
# 3. Under "Code security and analysis"
#    Enable vulnerability alerts (optional)
```

### Step 5.2: Add Topics (Optional)

```
Topics to add via GitHub web interface:
- picoctf
- ctf
- cybersecurity
- cryptography
- md5
- hash-collision
- web-exploitation
- security
```

---

## Phase 6: Subsequent Updates Workflow

### Update Pattern: Add New Content

```bash
# Example: Add new writeup for another challenge

# 1. Create new file
cat > EXPLOIT_GUIDE.md << 'EOF'
# Detailed Exploitation Guide
...
EOF

# 2. Stage changes
git add EXPLOIT_GUIDE.md

# 3. Check status
git status

# 4. Commit with message
git commit -m "Add: Detailed exploitation guide for MD5 collision"

# 5. Push to GitHub
git push origin main
```

### Update Pattern: Modify Existing File

```bash
# 1. Edit file (e.g., README.md)
nano README.md

# 2. Stage specific file
git add README.md

# 3. Commit
git commit -m "Update: Fix typo in verification section"

# 4. Push
git push origin main
```

### Update Pattern: Add Screenshots

```bash
# 1. Copy new screenshot
cp ~/Downloads/screenshot.png screenshots/

# 2. Stage
git add screenshots/

# 3. Commit
git commit -m "Add: Screenshot of successful challenge submission"

# 4. Push
git push origin main
```

---

## Phase 7: Collaboration and Maintenance

### Pull Latest Changes (if working on multiple machines)

```bash
# Fetch latest from GitHub
git fetch origin

# Merge remote main into local main
git merge origin/main

# Or use pull (fetch + merge combined)
git pull origin main
```

### Create Feature Branch (for major changes)

```bash
# Create new branch
git checkout -b feature/add-more-examples

# Make changes and commit
echo "New content" >> file.md
git add file.md
git commit -m "Add: More exploitation examples"

# Push branch to GitHub
git push origin feature/add-more-examples

# Create Pull Request on GitHub web interface
# Then merge after review
```

### View Repository Statistics

```bash
# Number of commits
git rev-list --count HEAD

# Recent commits
git log --oneline -10

# File statistics
git log --stat --pretty=format:"%H %s" | head -20
```

---

## Complete Command Summary

### One-Time Setup

```bash
# Create and initialize
mkdir -p ~/Projects/picoCTF-It-is-my-Birthday
cd ~/Projects/picoCTF-It-is-my-Birthday
git init

# Configure
git config user.name "6876h9"
git config user.email "your-email@example.com"

# Add files (assume they're already in directory)
git add .

# Initial commit
git commit -m "Initial commit: MD5 collision writeup"

# Add remote
git remote add origin https://github.com/6876h9/picoCTF-It-is-my-Birthday.git

# Rename branch and push
git branch -M main
git push -u origin main
```

### Quick Commands (After Initial Setup)

```bash
# Check status
git status

# Make changes, stage all
git add .

# Commit
git commit -m "Your message"

# Push
git push

# Or in one line:
git add . && git commit -m "Your message" && git push
```

---

## Authentication

### HTTPS Authentication (Recommended)

If prompted for password:
1. Use GitHub Personal Access Token instead of password
2. Generate token: https://github.com/settings/tokens
3. Scopes needed: `repo`, `read:user`

### SSH Authentication (Alternative)

```bash
# Generate SSH key (one time)
ssh-keygen -t ed25519 -C "your-email@example.com"

# Add to SSH agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub settings
cat ~/.ssh/id_ed25519.pub
# Copy and paste to https://github.com/settings/keys

# Use SSH URL instead
git remote set-url origin git@github.com:6876h9/picoCTF-It-is-my-Birthday.git
```

---

## Verification Checklist

After pushing to GitHub:

- [ ] Repository created at https://github.com/6876h9/picoCTF-It-is-my-Birthday
- [ ] All files visible in web interface
- [ ] README.md displays correctly
- [ ] Subdirectories (screenshots, collision_blocks) present
- [ ] .gitignore configured
- [ ] Initial commit visible in git log
- [ ] No sensitive data exposed (keys, credentials, etc.)
- [ ] Topics/tags added
- [ ] Description visible on repository home

---

## Troubleshooting

### Issue: "fatal: remote origin already exists"

```bash
# Remove existing remote
git remote remove origin

# Re-add with correct URL
git remote add origin https://github.com/6876h9/picoCTF-It-is-my-Birthday.git
```

### Issue: Authentication failed

```bash
# Update credentials
git config --global --unset user.password

# Next push will prompt for authentication
git push origin main

# Or use personal access token
# See "Authentication" section above
```

### Issue: Large files rejected

GitHub has 100 MB file size limit.

```bash
# For PDFs >100MB, use Git LFS
git lfs install
git lfs track "*.pdf"
git add .gitattributes
git add collision_blocks/*.pdf
git commit -m "Use Git LFS for large PDF files"
git push origin main
```

### Issue: Branch name mismatch

```bash
# Check current branch
git branch

# If on "master" instead of "main"
git branch -M main
git push -u origin main
```

---

## Repository Maintenance

### Regular Updates

```bash
# Pull before making changes
git pull origin main

# Make changes
git add .
git commit -m "Update: [description]"
git push origin main
```

### Archive Old Branches

```bash
# List all branches
git branch -a

# Delete local branch
git branch -d branch-name

# Delete remote branch
git push origin --delete branch-name
```

---

## Public Sharing

### Share Repository URL

```
Repository: https://github.com/6876h9/picoCTF-It-is-my-Birthday
Clone: git clone https://github.com/6876h9/picoCTF-It-is-my-Birthday.git
```

### Create Release (Optional)

```bash
# Tag for release
git tag -a v1.0 -m "Initial release"

# Push tag
git push origin v1.0

# Or use GitHub web interface for releases
```

---

## References

- Git Documentation: https://git-scm.com/doc
- GitHub Help: https://docs.github.com
- GitHub CLI: https://cli.github.com/
