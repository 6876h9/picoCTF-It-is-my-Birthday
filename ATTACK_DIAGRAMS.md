# Attack Diagrams and Visual Analysis

## 1. Complete Attack Flow

```
┌────────────────────────────────────────────────────────────────────┐
│                     ATTACK EXECUTION FLOW                          │
└────────────────────────────────────────────────────────────────────┘

Step 1: Vulnerability Identification
  ├─ Analyze application code
  ├─ Identify MD5 hash comparison: md5_file($file1) == md5_file($file2)
  ├─ Confirm file content check: if ($content1 != $content2)
  └─ Conclusion: Vulnerable to collision attack


Step 2: Collision Generation
  ├─ Obtain Wang-Yu collision generation algorithm
  ├─ Generate 128-byte collision blocks
  │  ├─ Block pair M, M'
  │  └─ Block pair N, N'
  │     such that f([s, M], M) = f([s, N], N') for any s
  └─ Output: Two collision files


Step 3: PDF Encapsulation
  ├─ Create File A (PDF format)
  │  ├─ PDF header: %PDF-1.4
  │  ├─ Catalog object
  │  ├─ Pages object
  │  ├─ Embed collision block 1
  │  └─ PDF trailer
  │
  ├─ Create File B (PDF format)
  │  ├─ PDF header: %PDF-1.4
  │  ├─ Catalog object
  │  ├─ Pages object
  │  ├─ Embed collision block 2
  │  └─ PDF trailer
  │
  └─ Property: md5(File A) = md5(File B) ✓


Step 4: Challenge Submission
  ├─ Upload File A and File B to web form
  │
  ├─ Server Validation Layer 1: File Type Check
  │  ├─ Check $_FILES["file1"]["type"] = "application/pdf" ✓
  │  └─ Check $_FILES["file2"]["type"] = "application/pdf" ✓
  │
  ├─ Server Validation Layer 2: Size Check
  │  ├─ Check $_FILES["file1"]["size"] < 18 * 1024 ✓
  │  └─ Check $_FILES["file2"]["size"] < 18 * 1024 ✓
  │
  ├─ Server Validation Layer 3: Content Differentiation
  │  ├─ Read content1 = file_get_contents($_FILES["file1"]["tmp_name"])
  │  ├─ Read content2 = file_get_contents($_FILES["file2"]["tmp_name"])
  │  └─ Check if ($content1 != $content2) ✓ (Files ARE different)
  │
  ├─ Server Validation Layer 4: Hash Comparison
  │  ├─ Compute hash1 = md5_file($_FILES["file1"]["tmp_name"])
  │  ├─ Compute hash2 = md5_file($_FILES["file2"]["tmp_name"])
  │  └─ Check if (hash1 == hash2) ✓ (Hashes MATCH)
  │
  └─ Server Response: SUCCESS - Flag retrieved


Step 5: Challenge Completion
  ├─ Server executes: highlight_file("index.php")
  ├─ Server displays: PHP source code (flag visible)
  └─ User captures: picoCTF{c0ngr4ts_u_r_1nvlt3d_c63bbaf}
```

---

## 2. Vulnerable Code Path

```
┌──────────────────────────────────────────────────────────────────┐
│              VULNERABLE CODE EXECUTION PATH                      │
└──────────────────────────────────────────────────────────────────┘

                          User Submits Form
                               │
                               ▼
                    ┌──────────────────────┐
                    │ POST /submit Received │
                    └──────────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ isset($_POST["submit"]) │
                    └──────────────────────┘
                               │
                ┌──────────────┴──────────────┐
                YES                          NO
                │                            │
                ▼                            ▼
         ┌─────────────┐            Return to Form
         │ Get File    │
         │ Metadata    │
         └─────────────┘
                │
                ▼
    ┌──────────────────────────────┐
    │ Check File Types             │
    │ $type1, $type2 = PDF?        │
    └──────────────────────────────┘
         │
         ├─ NO ──→ echo "Not a PDF!" ✗
         │
         YES
         │
         ▼
    ┌──────────────────────────────┐
    │ Check File Sizes             │
    │ $size1 < 18KB? $size2 < 18KB?│
    └──────────────────────────────┘
         │
         ├─ NO ──→ echo "File too large!" ✗
         │
         YES
         │
         ▼
    ┌──────────────────────────────┐
    │ Get File Contents            │
    │ $contents1, $contents2       │
    └──────────────────────────────┘
         │
         ▼
    ┌──────────────────────────────┐
    │ Content Differentiation      │
    │ if ($contents1 != $contents2)│
    └──────────────────────────────┘
         │
         ├─ NO ──→ echo "Files are not different!" ✗
         │
         YES (Collision files ARE different)
         │
         ▼
    ┌──────────────────────────────┐
    │ MD5 Hash Comparison          │
    │ md5_file(file1) ==           │
    │ md5_file(file2)?             │
    └──────────────────────────────┘
         │
         ├─ NO ──→ echo "MD5 hashes do not match!" ✗
         │
         YES (Collision hashes MATCH) ◄── VULNERABILITY
         │
         ▼
    ┌──────────────────────────────┐
    │ highlight_file("index.php")  │
    │ die()                        │
    └──────────────────────────────┘
         │
         ▼
    PHP Source Code Displayed
    Flag Retrieved ✓
```

---

## 3. MD5 Algorithm Flow

```
┌────────────────────────────────────────────────────────────────┐
│                    MD5 HASH COMPUTATION                        │
└────────────────────────────────────────────────────────────────┘

Input Message: arbitrary length binary data
       │
       ▼
┌─────────────────────┐
│ 1. Message Padding  │
│ - Append bit '1'    │
│ - Append bits '0'   │
│ - Append length     │
│ - Result: ≡ 0 (mod 512)
└─────────────────────┘
       │
       ▼
┌─────────────────────┐
│ 2. Process Blocks   │
│ 512-bit at a time   │
└─────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│ Initialize State:               │
│ A = 0x67452301                  │
│ B = 0xEFCDAB89                  │
│ C = 0x98BADCFE                  │
│ D = 0x10325476                  │
└─────────────────────────────────┘
       │
       ▼
    ┌──────────────────────────────────┐
    │ For each 512-bit block:          │
    │                                  │
    │  ┌────────────────────────────┐  │
    │  │ Round 1 (16 rounds)        │  │
    │  │ F(x,y,z) = (x∧y)∨(¬x∧z)   │  │
    │  └────────────────────────────┘  │
    │           │                      │
    │           ▼                      │
    │  ┌────────────────────────────┐  │
    │  │ Round 2 (16 rounds)        │  │
    │  │ F(x,y,z) = (x∧z)∨(y∧¬z)   │  │
    │  └────────────────────────────┘  │
    │           │                      │
    │           ▼                      │
    │  ┌────────────────────────────┐  │
    │  │ Round 3 (16 rounds)        │  │
    │  │ F(x,y,z) = x⊕y⊕z          │  │
    │  └────────────────────────────┘  │
    │           │                      │
    │           ▼                      │
    │  ┌────────────────────────────┐  │
    │  │ Round 4 (16 rounds)        │  │
    │  │ F(x,y,z) = y⊕(x∨¬z)       │  │
    │  └────────────────────────────┘  │
    │           │                      │
    │           ▼                      │
    │  Add result to state (A,B,C,D)   │
    └──────────────────────────────────┘
       │
       ▼ (Repeat for each block)
    ┌──────────────────────────┐
    │ Output Final State:      │
    │ A || B || C || D         │
    │ = 128-bit hash           │
    │ = 32 hex characters      │
    └──────────────────────────┘
```

---

## 4. Collision Block Structure

```
┌────────────────────────────────────────────────────────────────┐
│              MD5 COLLISION BLOCK STRUCTURE                      │
└────────────────────────────────────────────────────────────────┘

Total Collision Size: 128 bytes (1024 bits)

Layout:
┌────────────────────────────────────┐
│ Byte Offset    Size    Purpose     │
├────────────────────────────────────┤
│    0-15        16      Block M     │
│                        (Initial)   │
├────────────────────────────────────┤
│   16-31        16      Block M'    │
│                        (Collision) │
├────────────────────────────────────┤
│   32-47        16      Block N     │
│                        (Differential)
├────────────────────────────────────┤
│   48-63        16      Block N'    │
│                        (Differential)
├────────────────────────────────────┤
│   64-127       64      Padding     │
│                        (Variable)  │
└────────────────────────────────────┘

Wang-Yu Property:
  f([s, M], M) = f([s, N], N')
  for ANY initialization vector s

This means:
  - Different blocks (M ≠ M')
  - Same hash output
  - Works with any starting state
```

---

## 5. PDF File Structure Comparison

```
┌────────────────────────────────────────────────────────────────┐
│           PDF COLLISION FILE STRUCTURE                         │
└────────────────────────────────────────────────────────────────┘

File A (Invitation for Friend 1)
┌──────────────────────────────────┐
│ %PDF-1.4                         │ Header
├──────────────────────────────────┤
│ 1 0 obj                          │
│ << /Type /Catalog >>             │ Catalog
│ endobj                           │
├──────────────────────────────────┤
│ 2 0 obj                          │
│ << /Type /Pages >>               │ Pages
│ endobj                           │
├──────────────────────────────────┤
│ 3 0 obj                          │
│ << /Text "Friend 1 invited" >>   │ Content
│ endobj                           │
├──────────────────────────────────┤
│ [COLLISION BLOCK A]              │ Collision
│ (128 bytes - Part 1)             │ Data
├──────────────────────────────────┤
│ xref                             │
│ trailer                          │ Trailer
│ %%EOF                            │
└──────────────────────────────────┘
         ▲
         │
         │ md5(FileA) = XYZ123...


File B (Invitation for Friend 2)
┌──────────────────────────────────┐
│ %PDF-1.4                         │ Header
├──────────────────────────────────┤
│ 1 0 obj                          │
│ << /Type /Catalog >>             │ Catalog
│ endobj                           │
├──────────────────────────────────┤
│ 2 0 obj                          │
│ << /Type /Pages >>               │ Pages
│ endobj                           │
├──────────────────────────────────┤
│ 3 0 obj                          │
│ << /Text "Friend 2 invited" >>   │ Content
│ endobj                           │
├──────────────────────────────────┤
│ [COLLISION BLOCK B]              │ Collision
│ (128 bytes - Part 2)             │ Data (DIFFERENT)
├──────────────────────────────────┤
│ xref                             │
│ trailer                          │ Trailer
│ %%EOF                            │
└──────────────────────────────────┘
         ▲
         │
         │ md5(FileB) = XYZ123... (SAME!)

Key Property:
  FileA ≠ FileB (Different content, different collision blocks)
  md5(FileA) = md5(FileB) (Identical hash values)
  Both parse as valid PDFs
```

---

## 6. Validation State Diagram

```
┌────────────────────────────────────────────────────────────────┐
│         VALIDATION STATE TRANSITIONS                            │
└────────────────────────────────────────────────────────────────┘

                    ┌─────────────────┐
                    │   START STATE   │
                    │  Form Submitted │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────────┐
                    │ FILE TYPE VALID?    │
                    │ (application/pdf)   │
                    └────────┬────────────┘
                             │
         ┌───────────────────┴──────────────────┐
         NO                                      YES
         │                                      │
         ▼                                      ▼
     REJECT                           ┌──────────────────┐
     (Error)                          │ SIZE CHECK       │
                                      │ (<18 KB each)    │
                                      └────────┬─────────┘
                                               │
                           ┌───────────────────┴──────────────┐
                           NO                                  YES
                           │                                  │
                           ▼                                  ▼
                       REJECT                     ┌──────────────────────┐
                       (Error)                    │ CONTENT DIFFERENT?   │
                                                  │ (content1 ≠ content2)│
                                                  └────────┬─────────────┘
                                                           │
                             ┌─────────────────────────────┴───────────────┐
                             NO                                            YES
                             │                                             │
                             ▼                                             ▼
                         REJECT                                 ┌──────────────────┐
                         (Error)                                │ HASH COLLISION?  │
                                                                │ (MD5 match)      │
                                                                └────────┬─────────┘
                                                                         │
                                                   ┌─────────────────────┴────────┐
                                                   NO                             YES
                                                   │                             │
                                                   ▼                             ▼
                                               REJECT                        ┌──────────────┐
                                               (Error)                      │   ACCEPT     │
                                                                            │  SUCCESS!    │
                                                                            │  Flag Ret.   │
                                                                            └──────────────┘

Attacker's Path (Collision):
  START → Type ✓ → Size ✓ → Content Different ✓ → MD5 Match ✓ → SUCCESS
```

---

## 7. Cryptographic Attack Timeline

```
┌────────────────────────────────────────────────────────────────┐
│           ATTACK COMPLEXITY OVER TIME                          │
└────────────────────────────────────────────────────────────────┘

Year │ Event                          │ Complexity  │ Status
─────┼────────────────────────────────┼─────────────┼──────────
1992 │ MD5 published                  │ 2^128       │ Secure
─────┼────────────────────────────────┼─────────────┼──────────
2004 │ Wang et al. collision           │ 2^24        │ Broken
─────┼────────────────────────────────┼─────────────┼──────────
2007 │ Collision databases             │ 2^0         │ Trivial
─────┼────────────────────────────────┼─────────────┼──────────
2024 │ Still in use (THIS CHALLENGE)  │ 2^24        │ Exploited
─────┴────────────────────────────────┴─────────────┴──────────

Computational Cost Evolution:
┌─────────────────────────────────────────┐
│ Time to Collision (approximate)         │
├─────────────────────────────────────────┤
│ 2004: 1 hour (32-bit CPU)               │
│ 2010: 10 minutes (multi-core)           │
│ 2015: 2 seconds (GPU acceleration)      │
│ 2024: 0.1 seconds (modern GPU)          │
└─────────────────────────────────────────┘
```

---

## 8. Defense Comparison Matrix

```
┌────────────────────────────────────────────────────────────────┐
│         DEFENSE MECHANISMS COMPARISON                           │
└────────────────────────────────────────────────────────────────┘

Algorithm   Output  Collision  Status    Recommendation
           Size    Resistance

MD5         128b    BROKEN      ✗✗✗      NEVER
            (128b)  2^24        Deprecated

SHA-1       160b    BROKEN      ✗✗       LEGACY ONLY
            (160b)  2^63        Avoid

SHA-256     256b    SECURE      ✓✓✓      RECOMMENDED
            (256b)  2^128       Modern

SHA-3       256b    SECURE      ✓✓✓      RECOMMENDED
            (256b)  2^128       Latest

BLAKE2      256b    SECURE      ✓✓✓      RECOMMENDED
            (256b)  2^128       High-perf

HMAC-SHA256 256b    SECURE      ✓✓✓✓     BEST
            (256b)  2^128       +secret key
            +auth   2^256       Auth tag

Digital Sig 256b+   SECURE      ✓✓✓✓✓    OPTIMAL
            asymm   Collision   Authentication
                    + Auth      + Non-repudiation
```

---

## 9. Collision Generation Flow

```
┌────────────────────────────────────────────────────────────────┐
│       WANG-YU COLLISION GENERATION ALGORITHM                   │
└────────────────────────────────────────────────────────────────┘

START: Initialize IV
  │
  ├─ IV = (A, B, C, D) = any 128-bit value
  │
  ▼
SEARCH: Find collision pair
  │
  ├─ Initialize difference: ΔM₀
  │
  ├─ Compute forward:
  │  ├─ X = IV ⊕ F(ΔM₀)
  │  └─ Track state differences
  │
  ├─ Iterate through perturbations:
  │  ├─ Modify input bits systematically
  │  └─ Check if differences propagate correctly
  │
  ├─ Backtrack if propagation fails:
  │  └─ Adjust earlier round constants
  │
  └─ Continue until collision found
     (typical: 2^20 to 2^24 attempts)

SUCCESS: Collision pair found
  │
  ├─ Output: Message M and M'
  │
  ├─ Property: hash(M) = hash(M') ✓
  │
  └─ Time: <1 second (modern GPU)
```

---

## 10. System Architecture

```
┌────────────────────────────────────────────────────────────────┐
│           END-TO-END ATTACK ARCHITECTURE                       │
└────────────────────────────────────────────────────────────────┘

Attacker Machine
┌──────────────────────────────────────────────────────────┐
│ 1. Generate Collision Blocks                             │
│    ├─ FastColl tool                                      │
│    ├─ CUDA GPU (optional, for speed)                     │
│    └─ Output: M, M', N, N' (128 bytes)                  │
├──────────────────────────────────────────────────────────┤
│ 2. Create PDF Files                                      │
│    ├─ PDF A with collision block M                       │
│    ├─ PDF B with collision block N                       │
│    ├─ Both valid PDF structure                           │
│    └─ Output: pdf_a.pdf, pdf_b.pdf                      │
├──────────────────────────────────────────────────────────┤
│ 3. Verify Collision                                      │
│    ├─ Compute md5(pdf_a.pdf)                            │
│    ├─ Compute md5(pdf_b.pdf)                            │
│    └─ Verify equality                                    │
└──────────────────────────────────────────────────────────┘
                      │
                      │ HTTP POST
                      │ Multipart form-data
                      ▼
Target Web Server
┌──────────────────────────────────────────────────────────┐
│ 1. Receive Request                                       │
│    ├─ Parse multipart form                              │
│    ├─ Extract file1, file2                              │
│    └─ Save to temporary files                           │
├──────────────────────────────────────────────────────────┤
│ 2. Validation Layer 1 (Type)                            │
│    ├─ Check MIME type field                             │
│    └─ Result: PASS (application/pdf)                    │
├──────────────────────────────────────────────────────────┤
│ 3. Validation Layer 2 (Size)                            │
│    ├─ Check file size <18KB                             │
│    └─ Result: PASS                                      │
├──────────────────────────────────────────────────────────┤
│ 4. Validation Layer 3 (Content)                         │
│    ├─ Read both files                                   │
│    ├─ Compare content                                   │
│    └─ Result: PASS (files are different)                │
├──────────────────────────────────────────────────────────┤
│ 5. Validation Layer 4 (Hash) ◄── VULNERABLE LAYER       │
│    ├─ Compute md5(file1)                                │
│    ├─ Compute md5(file2)                                │
│    └─ Result: PASS (hashes match!) ⚠ ATTACK SUCCEEDS    │
├──────────────────────────────────────────────────────────┤
│ 6. Execute Success Handler                              │
│    ├─ highlight_file("index.php")                       │
│    ├─ Output PHP source code                            │
│    └─ Flag visible in response                          │
└──────────────────────────────────────────────────────────┘
                      │
                      │ HTTP Response with source code
                      ▼
Attacker Machine
┌──────────────────────────────────────────────────────────┐
│ Extract Flag                                             │
│ picoCTF{c0ngr4ts_u_r_1nvlt3d_c63bbaf}                  │
└──────────────────────────────────────────────────────────┘
```

---

## 11. Success Criteria Matrix

```
┌────────────────────────────────────────────────────────────────┐
│         ATTACK SUCCESS CRITERIA                                 │
└────────────────────────────────────────────────────────────────┘

Criterion               Required        Collision Achieves
─────────────────────────────────────────────────────────────────
File Type Check         application/pdf ✓ Both are valid PDFs
Size Check              <18 KB          ✓ Collision blocks fit
Content Check           Different       ✓ Different blocks
Hash Check              MD5 Match       ✓ Same hash output
─────────────────────────────────────────────────────────────────
Overall Result:         ALL PASS        ✓ ATTACK SUCCESSFUL
```

This visual documentation provides comprehensive understanding of the attack
mechanism, making it suitable for CTF competitors, security professionals,
and educational purposes.
