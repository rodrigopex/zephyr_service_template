#!/usr/bin/env python3
"""
Test script to validate the Copier template generates correct files
"""

import os
import sys
import tempfile
import shutil
from pathlib import Path

def test_template():
    """Test the template generation"""
    
    # Install copier if not available
    try:
        from copier import run_copy
    except ImportError:
        print("Installing copier...")
        os.system(f"{sys.executable} -m pip install copier --quiet")
        from copier import run_copy
    
    # Create temporary directory for output
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "test-service"
        
        print("Testing template generation...")
        print(f"Output directory: {output_path}")
        
        # Test data
        test_data = {
            "service_name": "Test",
            "service_description": "Test service for validation",
            "include_blink_example": True,
            "author_name": "Test Author",
            "year": "2024"
        }
        
        # Run copier
        try:
            run_copy(
                src_path=".",
                dst_path=str(output_path),
                data=test_data,
                unsafe=True,
                quiet=False
            )
        except Exception as e:
            print(f"❌ Error generating template: {e}")
            return False
        
        # Verify generated files
        expected_files = [
            "Kconfig",
            "module.yml",
            "CMakeLists.txt",
            "test_service.h",
            "test_service.c",
            "test_service.proto"
        ]
        
        print("\nChecking generated files...")
        all_files_exist = True
        for filename in expected_files:
            filepath = output_path / filename
            if filepath.exists():
                print(f"✓ {filename} exists")
                # Print first few lines for verification
                with open(filepath, 'r') as f:
                    lines = f.readlines()[:3]
                    for line in lines:
                        print(f"  {line.rstrip()}")
            else:
                print(f"✗ {filename} missing")
                all_files_exist = False
        
        if all_files_exist:
            print("\n✅ All expected files generated successfully!")
            
            # Display directory structure
            print("\nGenerated directory structure:")
            for root, dirs, files in os.walk(output_path):
                level = root.replace(str(output_path), '').count(os.sep)
                indent = ' ' * 2 * level
                print(f'{indent}{os.path.basename(root)}/')
                subindent = ' ' * 2 * (level + 1)
                for file in files:
                    print(f'{subindent}{file}')
            
            return True
        else:
            print("\n❌ Some files are missing!")
            return False

if __name__ == "__main__":
    success = test_template()
    sys.exit(0 if success else 1)
