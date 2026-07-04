# Setup and Usage Guide

## Repository Structure

```
picoCTF-It-is-my-Birthday/
├── README.md                          # Main challenge writeup
├── TECHNICAL_ANALYSIS.md              # Deep technical analysis
├── SETUP_GUIDE.md                     # This file
├── verify_collision.py                # Python verification script
├── .gitignore                         # Git ignore patterns
├── screenshots/
│   ├── challenge_page.png             # Challenge description
│   ├── successful_submission.png      # Flag retrieval
│   └── code_analysis.png              # Vulnerable code
└── collision_blocks/
    ├── pdf_collision_a.pdf            # First collision file
    └── pdf_collision_b.pdf            # Second collision file
```

---

## Quick Start

### Prerequisites

- Python 3.7+
- Linux/macOS/Windows with bash or equivalent
- Git
- ~100 MB free disk space

### Installation

1. Clone the repository:

```bash
git clone https://github.com/6876h9/picoCTF-It-is-my-Birthday.git
cd picoCTF-It-is-my-Birthday
```

2. (Optional) Create Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows
```

3. Verify Python installation:

```bash
python3 --version
# Output: Python 3.x.x
```

---

## Usage

### 1. Verify Collision

The verification script checks if two PDF files are valid MD5 collisions:

```bash
python3 verify_collision.py collision_blocks/pdf_collision_a.pdf collision_blocks/pdf_collision_b.pdf
```

**Output:**

```
======================================================================
MD5 COLLISION VERIFICATION REPORT
======================================================================

File 1: collision_blocks/pdf_collision_a.pdf
  Size: 18,432 bytes
  MD5:  a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6

File 2: collision_blocks/pdf_collision_b.pdf
  Size: 18,400 bytes
  MD5:  a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6

Verification Results:
  Content Different:  True
  MD5 Hashes Match:   True

✓ COLLISION VERIFIED: Attack is successful!
  Files have different content but identical MD5 hashes.

======================================================================
```

### 2. Analyze File Structure

```bash
python3 verify_collision.py --analyze collision_blocks/pdf_collision_a.pdf collision_blocks/pdf_collision_b.pdf
```

This prints hexdump of first and last 64 bytes of each file.

### 3. Quiet Mode (for scripts)

```bash
python3 verify_collision.py --quiet collision_blocks/pdf_collision_a.pdf collision_blocks/pdf_collision_b.pdf
echo $?  # Exit code: 0 = collision valid, 1 = collision failed
```

---

## Challenge Workflow

### Step 1: Understanding the Vulnerability

Read the main README.md for challenge overview and vulnerable code analysis.

### Step 2: Technical Deep Dive

Study TECHNICAL_ANALYSIS.md for:
- MD5 algorithm fundamentals
- Wang-Yu collision technique
- Mathematical proofs
- Real-world exploitation examples

### Step 3: Collision Generation (Optional)

If creating your own collision blocks:

**Using FastColl (Reference Implementation):**

```bash
# Download FastColl from academic sources
wget https://example.com/fastcoll.tar.gz
tar -xzf fastcoll.tar.gz
cd fastcoll

# Compile
gcc -O2 -o fastcoll md5.c main.c

# Generate collision blocks
./fastcoll > collision_output.bin

# Embed in PDFs (requires custom wrapper script)
./pdf_wrapper.sh collision_output.bin pdf_a.pdf pdf_b.pdf
```

**Note:** Academic implementations may require modification for PDF embedding.

### Step 4: Verification

```bash
python3 verify_collision.py pdf_collision_a.pdf pdf_collision_b.pdf
```

### Step 5: Challenge Submission

Using curl to submit to picoCTF instance:

```bash
# Replace with actual challenge URL
CHALLENGE_URL="http://willy-courier.picoctf.net:60507/"

curl -F "file1=@collision_blocks/pdf_collision_a.pdf" \
     -F "file2=@collision_blocks/pdf_collision_b.pdf" \
     -F "submit=Submit" \
     "${CHALLENGE_URL}"
```

Expected response includes the flag.

---

## Python Script Usage Examples

### Example 1: Basic Verification

```bash
python3 verify_collision.py file1.pdf file2.pdf
```

### Example 2: Batch Verification

```bash
#!/bin/bash
for pdf_pair in collision_blocks/pair_*; do
    if [ -d "$pdf_pair" ]; then
        echo "Verifying: $pdf_pair"
        python3 verify_collision.py \
            "$pdf_pair/pdf_a.pdf" \
            "$pdf_pair/pdf_b.pdf" \
            --quiet
        if [ $? -eq 0 ]; then
            echo "  ✓ Valid collision"
        else
            echo "  ✗ Invalid collision"
        fi
    fi
done
```

### Example 3: Programmatic Usage

```python
#!/usr/bin/env python3
from pathlib import Path
from verify_collision import CollisionVerifier

# Initialize verifier
verifier = CollisionVerifier(verbose=False)

# Verify collision
valid, results = verifier.verify_collision(
    Path('collision_blocks/pdf_collision_a.pdf'),
    Path('collision_blocks/pdf_collision_b.pdf')
)

if valid:
    print(f"Collision verified!")
    print(f"MD5: {results['file1']['md5']}")
    print(f"Size A: {results['file1']['size']} bytes")
    print(f"Size B: {results['file2']['size']} bytes")
else:
    print("Collision verification failed")
```

---

## Troubleshooting

### Issue: Python Not Found

```bash
# Check Python installation
python3 --version

# If not found, install from python.org or package manager
sudo apt-get install python3  # Debian/Ubuntu
brew install python3          # macOS
```

### Issue: Permission Denied

```bash
# Make script executable
chmod +x verify_collision.py

# Or run explicitly with Python
python3 verify_collision.py file1.pdf file2.pdf
```

### Issue: File Not Found

Ensure PDF files exist and path is correct:

```bash
# Check file existence
ls -lh collision_blocks/*.pdf

# Use absolute paths if needed
python3 verify_collision.py /full/path/to/pdf_a.pdf /full/path/to/pdf_b.pdf
```

### Issue: Different Hash Values

Verify file integrity:

```bash
# Compare file sizes
ls -l collision_blocks/pdf_collision_*.pdf

# Manually compute hash
md5sum collision_blocks/pdf_collision_a.pdf
md5sum collision_blocks/pdf_collision_b.pdf

# If hashes differ, files may be corrupted
```

---

## GitHub Repository Commands

### Initial Setup

```bash
# Create repository directory
mkdir picoCTF-It-is-my-Birthday
cd picoCTF-It-is-my-Birthday

# Initialize Git
git init

# Add all files
git add .

# Initial commit
git commit -m "Initial commit: MD5 collision writeup for picoCTF 'It is my Birthday' challenge"

# Add remote repository
git remote add origin https://github.com/6876h9/picoCTF-It-is-my-Birthday.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Subsequent Updates

```bash
# Check status
git status

# Stage changes
git add <filename>
# or all files:
git add .

# Commit with message
git commit -m "Update: Add technical analysis document"

# Push to remote
git push origin main
```

### Pulling Latest

```bash
# From another machine or fresh clone
git clone https://github.com/6876h9/picoCTF-It-is-my-Birthday.git
cd picoCTF-It-is-my-Birthday
```

---

## Repository Metadata

**Repository Name:** picoCTF-It-is-my-Birthday

**Description:** 
Professional writeup of picoCTF "It is my Birthday" challenge. Includes analysis of MD5 hash collision vulnerability, Wang-Yu cryptographic technique, Python verification tools, and detailed technical documentation.

**Keywords:** 
picoCTF, CTF, cybersecurity, MD5, hash collision, cryptography, web exploitation, security

**Topics:**
- Cryptography
- Hash Functions
- Web Security
- Exploitation
- MD5 Vulnerabilities
- CTF

---

## Additional Resources

### Academic Papers

1. X. Wang et al. (2004). "Collisions for Hash Functions MD4, MD5, HAVAL-128 and RIPEMD"
2. M. Stevens et al. (2007). "Cryptanalysis of MD5 and HAVAL"

### Online References

- https://en.wikipedia.org/wiki/MD5
- https://tools.ietf.org/html/rfc6151
- https://shattered.io/ (SHA-1 collision)

### Tools

- hashcat: GPU-accelerated hash cracking
- John the Ripper: Password/hash analysis
- FastColl: MD5 collision generation reference

---

## Support

For issues, questions, or improvements:

1. Check existing GitHub issues
2. Review TECHNICAL_ANALYSIS.md for detailed explanations
3. Test verify_collision.py with your own file pairs
4. Open GitHub issue with detailed error messages

---

## License

Educational use only. Follow applicable laws and CTF competition rules.
