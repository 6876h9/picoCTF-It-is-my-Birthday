#!/bin/bash
################################################################################
# GitHub Upload Script for picoCTF-It-is-my-Birthday Repository
# Author: 6876h9
# Purpose: Complete repository upload to GitHub with exact commands
# Usage: bash UPLOAD_TO_GITHUB.sh
################################################################################

set -e

echo "================================================================================"
echo "       GitHub Repository Upload - picoCTF-It-is-my-Birthday"
echo "================================================================================"
echo ""

# Color codes for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Repository information
REPO_NAME="picoCTF-It-is-my-Birthday"
GITHUB_USERNAME="6876h9"
REPO_URL="https://github.com/${GITHUB_USERNAME}/${REPO_NAME}.git"

echo -e "${YELLOW}Repository Configuration:${NC}"
echo "  Name:     $REPO_NAME"
echo "  Username: $GITHUB_USERNAME"
echo "  URL:      $REPO_URL"
echo ""

# Step 1: Check if Git is installed
echo -e "${BLUE}[Step 1] Checking Git installation...${NC}"
if ! command -v git &> /dev/null; then
    echo "ERROR: Git is not installed. Please install Git first."
    echo "  Ubuntu/Debian: sudo apt-get install git"
    echo "  macOS:         brew install git"
    echo "  Windows:       https://git-scm.com/download/win"
    exit 1
fi
git_version=$(git --version)
echo -e "${GREEN}✓ Git installed: $git_version${NC}"
echo ""

# Step 2: Configure Git user (if needed)
echo -e "${BLUE}[Step 2] Configuring Git user...${NC}"
git_user=$(git config --global user.name 2>/dev/null || echo "")
if [ -z "$git_user" ]; then
    echo "  Git user not configured. Setting up..."
    read -p "  Enter your Git username (or press Enter for '$GITHUB_USERNAME'): " username
    username=${username:-$GITHUB_USERNAME}
    read -p "  Enter your email address: " email
    git config --global user.name "$username"
    git config --global user.email "$email"
    echo -e "${GREEN}✓ Git user configured${NC}"
else
    echo -e "${GREEN}✓ Git user already configured: $git_user${NC}"
fi
echo ""

# Step 3: Initialize repository (if not already initialized)
echo -e "${BLUE}[Step 3] Initializing local Git repository...${NC}"
if [ -d ".git" ]; then
    echo -e "${GREEN}✓ Git repository already initialized${NC}"
else
    git init
    echo -e "${GREEN}✓ Git repository initialized${NC}"
fi
echo ""

# Step 4: Verify files
echo -e "${BLUE}[Step 4] Verifying project files...${NC}"
required_files=(
    "README.md"
    "TECHNICAL_ANALYSIS.md"
    "SETUP_GUIDE.md"
    "GIT_WORKFLOW.md"
    "ATTACK_DIAGRAMS.md"
    "REPOSITORY_SUMMARY.md"
    "verify_collision.py"
    ".gitignore"
)

missing_files=0
for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo -e "  ${GREEN}✓${NC} $file"
    else
        echo -e "  ${YELLOW}!${NC} Missing: $file"
        ((missing_files++))
    fi
done

if [ $missing_files -gt 0 ]; then
    echo -e "${YELLOW}Warning: $missing_files file(s) missing${NC}"
fi
echo ""

# Step 5: Stage files
echo -e "${BLUE}[Step 5] Staging all files...${NC}"
git add .
echo -e "${GREEN}✓ Files staged${NC}"
echo ""

# Step 6: Create initial commit
echo -e "${BLUE}[Step 6] Creating initial commit...${NC}"
git status --short
echo ""
read -p "  Commit these files? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    git commit -m "Initial commit: MD5 collision writeup for picoCTF 'It is my Birthday'

- Add comprehensive README with challenge analysis
- Include technical deep-dive on MD5 and Wang-Yu collision
- Add Python verification script for collision detection
- Include setup guide and GitHub workflow documentation
- Add attack diagrams and technical specifications
- Include repository summary and quick reference guides"
    echo -e "${GREEN}✓ Commit created${NC}"
else
    echo "Commit cancelled"
    exit 1
fi
echo ""

# Step 7: Rename branch to main
echo -e "${BLUE}[Step 7] Configuring main branch...${NC}"
current_branch=$(git rev-parse --abbrev-ref HEAD)
if [ "$current_branch" != "main" ]; then
    git branch -M main
    echo -e "${GREEN}✓ Branch renamed to main${NC}"
else
    echo -e "${GREEN}✓ Already on main branch${NC}"
fi
echo ""

# Step 8: Add remote repository
echo -e "${BLUE}[Step 8] Adding GitHub remote...${NC}"
if git remote get-url origin &> /dev/null; then
    echo -e "${YELLOW}Remote already configured${NC}"
    git remote -v
else
    git remote add origin "$REPO_URL"
    echo -e "${GREEN}✓ Remote added:${NC}"
    git remote -v
fi
echo ""

# Step 9: Push to GitHub
echo -e "${BLUE}[Step 9] Pushing to GitHub...${NC}"
echo "  Note: You may be prompted for GitHub authentication"
echo "  Use Personal Access Token instead of password (if using HTTPS)"
echo ""

read -p "  Push to GitHub now? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    git push -u origin main
    echo -e "${GREEN}✓ Pushed to GitHub${NC}"
else
    echo "Push cancelled"
    echo "To push later, run: git push -u origin main"
    exit 0
fi
echo ""

# Step 10: Verify
echo -e "${BLUE}[Step 10] Verifying repository...${NC}"
git log --oneline -1
echo ""
echo -e "${GREEN}✓ Repository URL:${NC}"
echo "  $REPO_URL"
echo ""

echo "================================================================================"
echo -e "${GREEN}SUCCESS!${NC} Repository uploaded to GitHub"
echo "================================================================================"
echo ""
echo "Next steps:"
echo "  1. Visit: $REPO_URL"
echo "  2. Configure repository settings on GitHub (optional)"
echo "  3. Share the link with others"
echo ""
echo "To make changes later:"
echo "  1. Edit files"
echo "  2. Run: git add ."
echo "  3. Run: git commit -m \"Your message\""
echo "  4. Run: git push"
echo ""
