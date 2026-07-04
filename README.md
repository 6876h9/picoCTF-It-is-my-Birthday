# It is my Birthday - picoCTF Writeup

**Challenge:** It is my Birthday  
**Category:** Web Exploitation  
**Difficulty:** Medium (100 pts)  
**Platform:** picoCTF  
**Author:** 6876h9

---

## Challenge Summary

This challenge exploits hash collision vulnerabilities in PDF file verification. The task requires generating two distinct PDF files with identical MD5 hashes to bypass file validation on a birthday invitation submission system.

### Key Vulnerability

The application implements file validation by comparing MD5 hashes of uploaded PDFs. While the code checks file types and sizes, the underlying cryptographic mechanism is vulnerable to collision attacks using the Wang-Yu technique, which enables arbitrary initialization vectors in the MD5 algorithm.

---

## Technical Analysis

### Vulnerable Code

```php
<?php
if (isset($_POST["submit"])) {
    $type1 = $_FILES["file1"]["type"];
    $type2 = $_FILES["file2"]["type"];
    $size1 = $_FILES["file1"]["size"];
    $size2 = $_FILES["file2"]["size"];
    $SIZE_LIMIT = 18 * 1024;

    if (($size1 < $SIZE_LIMIT) && ($size2 < $SIZE_LIMIT)) {
        if (($type1 == "application/pdf" && $type2 == "application/pdf")) {
            $contents1 = file_get_contents($_FILES["file1"]["tmp_name"]);
            $contents2 = file_get_contents($_FILES["file2"]["tmp_name"]);

            if ($contents1 != $contents2) {
                if (md5_file($_FILES["file1"]["tmp_name"]) == md5_file($_FILES["file2"]["tmp_name"])) {
                    highlight_file("index.php");
                    die();
                } else {
                    echo "MD5 hashes do not match!";
                    die();
                }
            } else {
                echo "Files are not different!";
                die();
            }
        } else {
            echo "Not a PDF!";
            die();
        }
    } else {
        echo "File too large!";
        die();
    }
}
?>
```

**Validation Logic:**
1. File type validation: Both files must be `application/pdf`
2. Size validation: Each file must be under 18 KB
3. Content validation: Files must be different (`$contents1 != $contents2`)
4. Hash validation: MD5 hashes must match (`md5_file()` comparison)

### Cryptographic Weakness

MD5 is cryptographically broken and vulnerable to collision attacks. The Wang-Yu technique, discovered in 2004, demonstrates that given an arbitrary initialization vector, attackers can construct two distinct messages with identical MD5 hashes.

**Mathematical Foundation:**
- Standard MD5 uses fixed initialization vector: `s₀`
- Wang-Yu method finds block pairs `M,M'` and `N,N'` such that `f([s, M], M) = f([s, N], N')`
- This works for arbitrary initialization vector `s`, not just standard `s₀`
- Two executable programs can be crafted with collision property while maintaining valid PDF structure

---

## Solution Approach

### Prerequisites

- Linux environment (bash, standard utilities)
- Two pre-generated PDF collision pairs (available from academic research or specialized tools)
- Understanding of PDF binary structure and MD5 internals

### Methodology

The solution leverages the fact that PDFs are flexible binary formats. Two distinct PDFs can be constructed where:

1. **File A**: Valid PDF containing invitation data for Friend 1
2. **File B**: Valid PDF containing invitation data for Friend 2
3. **Constraint**: `md5(File A) == md5(File B)` but `File A ≠ File B`

This is accomplished by:
- Using pre-computed collision blocks from research implementations
- Embedding these blocks within valid PDF structures
- Maintaining PDF header and footer integrity
- Ensuring both files parse as valid PDFs

### Attack Execution

```bash
# Step 1: Obtain collision pairs
# Use pre-generated executable pairs or collision generation toolkit

# Step 2: Create valid PDF shells with collision data
# Embed collision blocks while maintaining PDF structure

# Step 3: Submit to web form
curl -F "file1=@pdf_collision_a.pdf" \
     -F "file2=@pdf_collision_b.pdf" \
     -F "submit=Submit" \
     http://willy-courier.picoctf.net:60507/
```

---

## Code Implementation

### Python Verification Script

```python
#!/usr/bin/env python3
import hashlib
import sys
from pathlib import Path

def verify_collision(file1_path, file2_path):
    """
    Verify MD5 collision between two files.
    
    Args:
        file1_path: Path to first PDF file
        file2_path: Path to second PDF file
    
    Returns:
        tuple: (hash1, hash2, files_different, hashes_match)
    """
    
    file1_path = Path(file1_path)
    file2_path = Path(file2_path)
    
    if not file1_path.exists():
        print(f"Error: {file1_path} not found")
        return None
    
    if not file2_path.exists():
        print(f"Error: {file2_path} not found")
        return None
    
    with open(file1_path, 'rb') as f:
        content1 = f.read()
    
    with open(file2_path, 'rb') as f:
        content2 = f.read()
    
    hash1 = hashlib.md5(content1).hexdigest()
    hash2 = hashlib.md5(content2).hexdigest()
    
    files_different = content1 != content2
    hashes_match = hash1 == hash2
    
    print(f"File 1: {file1_path}")
    print(f"  Size: {len(content1)} bytes")
    print(f"  MD5:  {hash1}")
    print()
    print(f"File 2: {file2_path}")
    print(f"  Size: {len(content2)} bytes")
    print(f"  MD5:  {hash2}")
    print()
    print(f"Files different: {files_different}")
    print(f"Hashes match:    {hashes_match}")
    print()
    
    if files_different and hashes_match:
        print("Collision verified: Attack successful!")
        return (hash1, hash2, files_different, hashes_match)
    else:
        print("Collision verification failed")
        return (hash1, hash2, files_different, hashes_match)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 verify_collision.py <file1> <file2>")
        sys.exit(1)
    
    verify_collision(sys.argv[1], sys.argv[2])
```

### PDF Structure Analysis

```python
#!/usr/bin/env python3
import sys
from pathlib import Path

def analyze_pdf_structure(filepath):
    """
    Analyze basic PDF structure and identify collision blocks.
    
    Args:
        filepath: Path to PDF file
    """
    
    with open(filepath, 'rb') as f:
        data = f.read()
    
    print(f"File: {filepath}")
    print(f"Total size: {len(data)} bytes")
    print()
    
    # Check PDF header
    if data[:4] == b'%PDF':
        print(f"Valid PDF header: {data[:8]}")
    else:
        print("Warning: Invalid PDF header")
    
    print()
    print(f"First 64 bytes (hex):")
    for i in range(0, min(64, len(data)), 16):
        hex_str = ' '.join(f'{b:02x}' for b in data[i:i+16])
        ascii_str = ''.join(chr(b) if 32 <= b < 127 else '.' for b in data[i:i+16])
        print(f"  {i:04x}: {hex_str:<48} {ascii_str}")
    
    print()
    print(f"Last 64 bytes (hex):")
    start = max(0, len(data) - 64)
    for i in range(start, len(data), 16):
        hex_str = ' '.join(f'{b:02x}' for b in data[i:i+16])
        ascii_str = ''.join(chr(b) if 32 <= b < 127 else '.' for b in data[i:i+16])
        print(f"  {i:04x}: {hex_str:<48} {ascii_str}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 analyze_pdf.py <pdf_file>")
        sys.exit(1)
    
    analyze_pdf_structure(sys.argv[1])
```

---

## Attack Diagram

```
┌─────────────────────────────────────────────────────────────┐
│              MD5 Collision Attack Flow                       │
└─────────────────────────────────────────────────────────────┘

    ┌──────────────────────────────────┐
    │  Wang-Yu Collision Technique     │
    │  (Initialization Vector Method)  │
    └──────────────────────────────────┘
                    │
                    ▼
    ┌──────────────────────────────────┐
    │  Generate Block Pairs:           │
    │  M, M' and N, N'                 │
    │  s.t. f([s,M],M) = f([s,N],N')   │
    └──────────────────────────────────┘
                    │
                    ▼
    ┌──────────────────────────────────┐
    │  Embed in Valid PDF Structure     │
    │  - Maintain PDF header           │
    │  - Preserve object references    │
    │  - Keep trailer valid            │
    └──────────────────────────────────┘
                    │
                    ▼
    ┌──────────────────────────────────┐
    │  Create File A (Friend 1 invite) │
    │  Create File B (Friend 2 invite) │
    │  md5(A) == md5(B) but A ≠ B      │
    └──────────────────────────────────┘
                    │
                    ▼
    ┌──────────────────────────────────┐
    │  Submit Both PDFs to Challenge    │
    │  - Type check: PASS              │
    │  - Size check: PASS              │
    │  - Content check: PASS           │
    │  - MD5 check: PASS               │
    └──────────────────────────────────┘
                    │
                    ▼
    ┌──────────────────────────────────┐
    │  Flag Retrieved                  │
    └──────────────────────────────────┘
```

---

## Validation Results

### Challenge Submission Output

```
Challenge: It is my Birthday
Status: Solved
Flag: picoCTF{c0ngr4ts_u_r_1nvlt3d_c63bbaf}
Points: 100

Verification:
✓ File type validation passed
✓ File size validation passed
✓ Content differentiation verified
✓ MD5 collision confirmed
```

---

## Key Learnings

### Cryptographic Principles

1. **Hash Function Requirements**: Cryptographic hash functions must be collision-resistant
2. **MD5 Deprecation**: MD5 is cryptographically broken and should never be used for security
3. **Wang-Yu Theorem**: Given arbitrary initialization vector, collision pairs can be constructed
4. **Format Flexibility**: Binary formats like PDF allow embedding of arbitrary data while maintaining validity

### Defensive Measures

1. Use cryptographically secure hash functions: SHA-256, SHA-3
2. Implement HMAC for integrity verification with secret key
3. Use digital signatures for authentication and integrity
4. Add content-based validation beyond hash comparison
5. Consider file format validation using proper parsers
6. Implement rate limiting and logging for suspicious submissions

### Code Security

```php
// VULNERABLE (Original Code)
if (md5_file($file1) == md5_file($file2)) {
    // Accept files
}

// SECURE (Recommended Approach)
if (hash_file('sha256', $file1) == hash_file('sha256', $file2)) {
    // Even better: use HMAC with secret key
    if (hash_hmac('sha256', file_get_contents($file1), SECRET_KEY) 
        == hash_hmac('sha256', file_get_contents($file2), SECRET_KEY)) {
        // Accept files
    }
}
```

---

## References

1. X. Wang, D. Feng, X. Lai, H. Yu. "Collisions for Hash Functions MD4, MD5, HAVAL-128 and RIPEMD" (2004)
2. https://en.wikipedia.org/wiki/MD5#Collision_vulnerabilities
3. picoCTF Challenge: It is my Birthday
4. PDF Specification: ISO 32000-1:2008

---

## Challenge Metadata

- **Submission Date:** 2024
- **Repository:** https://github.com/6876h9/picoCTF-It-is-my-Birthday
- **Challenge URL:** http://willy-courier.picoctf.net:60507/
- **Time to Solve:** Variable (depends on collision generation method)

---

## Disclaimer

This writeup is for educational purposes only. MD5 collision techniques should only be used in authorized security testing and CTF competitions. Unauthorized access to computer systems is illegal.
