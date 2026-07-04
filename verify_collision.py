#!/usr/bin/env python3
"""
MD5 Hash Collision Verification Script
Challenge: It is my Birthday (picoCTF)
Author: 6876h9

This script verifies that two PDF files have identical MD5 hashes
while maintaining different binary content.
"""

import hashlib
import sys
import argparse
from pathlib import Path
from typing import Tuple, Optional


class CollisionVerifier:
    """Utility class for verifying MD5 collisions between files."""
    
    def __init__(self, verbose: bool = True):
        self.verbose = verbose
    
    def compute_md5(self, filepath: Path) -> str:
        """
        Compute MD5 hash of file in chunks.
        
        Args:
            filepath: Path to file
        
        Returns:
            Hexadecimal MD5 hash string
        """
        md5_hash = hashlib.md5()
        with open(filepath, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                md5_hash.update(chunk)
        return md5_hash.hexdigest()
    
    def get_file_info(self, filepath: Path) -> dict:
        """
        Get file information including size and hash.
        
        Args:
            filepath: Path to file
        
        Returns:
            Dictionary containing file metadata
        """
        if not filepath.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        with open(filepath, 'rb') as f:
            content = f.read()
        
        return {
            'path': str(filepath),
            'size': len(content),
            'md5': self.compute_md5(filepath),
            'content': content
        }
    
    def verify_collision(self, file1: Path, file2: Path) -> Tuple[bool, dict]:
        """
        Verify MD5 collision between two files.
        
        Collision criteria:
        1. Files must have different content (file1 != file2)
        2. Files must have identical MD5 hashes
        3. Files must be valid binary objects
        
        Args:
            file1: Path to first file
            file2: Path to second file
        
        Returns:
            Tuple of (collision_valid, results_dict)
        """
        try:
            info1 = self.get_file_info(file1)
            info2 = self.get_file_info(file2)
        except FileNotFoundError as e:
            if self.verbose:
                print(f"Error: {e}")
            return False, {'error': str(e)}
        
        content_different = info1['content'] != info2['content']
        hashes_match = info1['md5'] == info2['md5']
        collision_valid = content_different and hashes_match
        
        results = {
            'file1': info1,
            'file2': info2,
            'content_different': content_different,
            'hashes_match': hashes_match,
            'collision_valid': collision_valid
        }
        
        if self.verbose:
            self._print_results(results)
        
        return collision_valid, results
    
    def _print_results(self, results: dict) -> None:
        """Print verification results in formatted output."""
        print("\n" + "="*70)
        print("MD5 COLLISION VERIFICATION REPORT")
        print("="*70 + "\n")
        
        if 'error' in results:
            print(f"Error: {results['error']}\n")
            return
        
        file1 = results['file1']
        file2 = results['file2']
        
        print(f"File 1: {file1['path']}")
        print(f"  Size: {file1['size']:,} bytes")
        print(f"  MD5:  {file1['md5']}\n")
        
        print(f"File 2: {file2['path']}")
        print(f"  Size: {file2['size']:,} bytes")
        print(f"  MD5:  {file2['md5']}\n")
        
        print("Verification Results:")
        print(f"  Content Different:  {results['content_different']}")
        print(f"  MD5 Hashes Match:   {results['hashes_match']}")
        print()
        
        if results['collision_valid']:
            print("✓ COLLISION VERIFIED: Attack is successful!")
            print("  Files have different content but identical MD5 hashes.")
        else:
            print("✗ COLLISION FAILED: Files do not meet collision criteria")
            if not results['content_different']:
                print("  - Files have identical content (must be different)")
            if not results['hashes_match']:
                print("  - MD5 hashes do not match (must be identical)")
        
        print("\n" + "="*70 + "\n")


class PDFValidator:
    """Utility class for basic PDF format validation."""
    
    PDF_HEADER = b'%PDF'
    
    @staticmethod
    def is_valid_pdf(filepath: Path) -> bool:
        """
        Check if file has valid PDF header.
        
        Args:
            filepath: Path to file
        
        Returns:
            True if file starts with PDF header
        """
        try:
            with open(filepath, 'rb') as f:
                header = f.read(4)
            return header == PDFValidator.PDF_HEADER
        except (FileNotFoundError, IOError):
            return False
    
    @staticmethod
    def print_hex_dump(filepath: Path, num_bytes: int = 64) -> None:
        """
        Print hexadecimal dump of file header and footer.
        
        Args:
            filepath: Path to file
            num_bytes: Number of bytes to display
        """
        with open(filepath, 'rb') as f:
            data = f.read()
        
        print(f"\nFile: {filepath}")
        print(f"Total size: {len(data)} bytes\n")
        
        # Check PDF header
        if data[:4] == PDFValidator.PDF_HEADER:
            print(f"Valid PDF header: {data[:8]}\n")
        else:
            print("Warning: Invalid PDF header\n")
        
        # Header dump
        print("First 64 bytes (hexdump):")
        for i in range(0, min(num_bytes, len(data)), 16):
            hex_str = ' '.join(f'{b:02x}' for b in data[i:i+16])
            ascii_str = ''.join(
                chr(b) if 32 <= b < 127 else '.' for b in data[i:i+16]
            )
            print(f"  {i:04x}: {hex_str:<48} {ascii_str}")
        
        # Footer dump
        print(f"\nLast 64 bytes (hexdump):")
        start = max(0, len(data) - num_bytes)
        for i in range(start, len(data), 16):
            hex_str = ' '.join(f'{b:02x}' for b in data[i:i+16])
            ascii_str = ''.join(
                chr(b) if 32 <= b < 127 else '.' for b in data[i:i+16]
            )
            print(f"  {i:04x}: {hex_str:<48} {ascii_str}")
        
        print()


def main():
    """Main entry point for collision verification."""
    parser = argparse.ArgumentParser(
        description='Verify MD5 collision between two files'
    )
    parser.add_argument(
        'file1',
        type=Path,
        help='Path to first file'
    )
    parser.add_argument(
        'file2',
        type=Path,
        help='Path to second file'
    )
    parser.add_argument(
        '--analyze',
        action='store_true',
        help='Print hexdump analysis of files'
    )
    parser.add_argument(
        '--quiet',
        action='store_true',
        help='Suppress verbose output'
    )
    
    args = parser.parse_args()
    
    # Verify collision
    verifier = CollisionVerifier(verbose=not args.quiet)
    collision_valid, results = verifier.verify_collision(args.file1, args.file2)
    
    # Optional: PDF validation
    if args.file1.suffix.lower() == '.pdf':
        if PDFValidator.is_valid_pdf(args.file1):
            if not args.quiet:
                print(f"✓ {args.file1} has valid PDF header")
        else:
            if not args.quiet:
                print(f"✗ {args.file1} has invalid PDF header")
    
    if args.file2.suffix.lower() == '.pdf':
        if PDFValidator.is_valid_pdf(args.file2):
            if not args.quiet:
                print(f"✓ {args.file2} has valid PDF header")
        else:
            if not args.quiet:
                print(f"✗ {args.file2} has invalid PDF header")
    
    # Optional: Hexdump analysis
    if args.analyze:
        PDFValidator.print_hex_dump(args.file1)
        PDFValidator.print_hex_dump(args.file2)
    
    # Exit code based on collision validity
    sys.exit(0 if collision_valid else 1)


if __name__ == '__main__':
    main()
