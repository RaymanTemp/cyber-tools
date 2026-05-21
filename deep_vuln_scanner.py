#!/usr/bin/env python3
import os
import re

# Look for specific vulnerability patterns in CB-MPC codebase
def analyze_buffer_management():
    critical_patterns = []
    
    # Pattern 1: Buffer allocation without bounds checking
    critical_patterns.append({
        'name': 'Unsafe Buffer Allocation',
        'pattern': r'new\s+byte_t\[\s*([^]]*)\s*\]',
        'description': 'Dynamic buffer allocation without bounds checking'
    })
    
    # Pattern 2: Array indexing without bounds
    critical_patterns.append({
        'name': 'Array Index Without Bounds Check',
        'pattern': r'data\[[^\]]*\]\s*=',
        'description': 'Array access that intentionally skips bounds checking'
    })
    
    # Pattern 3: memcpy/memmove with user-controlled size
    critical_patterns.append({
        'name': 'Memory Copy Operations',
        'pattern': r'(memcpy|memmove)\s*\([^,]+,\s*[^,]+,\s*([^)]+)\)',
        'description': 'Memory operations that could overflow'
    })
    
    # Pattern 4: Buffer resize operations
    critical_patterns.append({
        'name': 'Buffer Resize',
        'pattern': r'resize\s*\(\s*([^)]+)\s*\)',
        'description': 'Buffer resize that could cause reallocation issues'
    })
    
    # Pattern 5: Pointer arithmetic
    critical_patterns.append({
        'name': 'Pointer Arithmetic',
        'pattern': r'[a-zA-Z_][a-zA-Z0-9_]*\s*\+\s*[a-zA-Z0-9_]+',
        'description': 'Pointer arithmetic that could go out of bounds'
    })
    
    return critical_patterns

def scan_for_critical_vulns(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            lines = content.split('\n')
            
        critical_findings = []
        patterns = analyze_buffer_management()
        
        for line_num, line in enumerate(lines, 1):
            line_stripped = line.strip()
            if not line_stripped or line_stripped.startswith('//'):
                continue
                
            for pattern_info in patterns:
                matches = re.findall(pattern_info['pattern'], line_stripped, re.IGNORECASE)
                if matches:
                    critical_findings.append({
                        'file': file_path,
                        'line': line_num,
                        'pattern': pattern_info['name'],
                        'description': pattern_info['description'],
                        'code': line_stripped,
                        'matches': matches
                    })
        
        return critical_findings
    except Exception as e:
        return []

def main():
    base_dir = "cb-mpc-analysis"
    all_critical = []
    
    # Focus on core buffer management files
    critical_files = [
        "src/cbmpc/core/buf.cpp",  # buf_t implementation
        "src/cbmpc/core/buf.h",  # buffer header
        "src/cbmpc/core/buf128.h",  # buf128_t
        "src/cbmpc/crypto/base_ecc_secp256k1.cpp",  # secp256k1 implementation
        "src/cbmpc/crypto/base_rsa_oaep.cpp"  # RSA OAEP
    ]
    
    # Scan critical files first
    for file_path in critical_files:
        full_path = os.path.join(base_dir, file_path)
        if os.path.exists(full_path):
            findings = scan_for_critical_vulns(full_path)
            all_critical.extend(findings)
    
    # Also scan all source files for critical patterns
    for root, dirs, files in os.walk(os.path.join(base_dir, "src")):
        if 'vendors' in root:
            continue
            
        for file in files:
            if file.endswith(('.c', '.cpp', '.h', '.hpp')):
                filepath = os.path.join(root, file)
                findings = scan_for_critical_vulns(filepath)
                all_critical.extend(findings)
    
    # Print critical findings
    print("=== CRITICAL MEMORY VULNERABILITY ANALYSIS ===")
    print(f"Found {len(all_critical)} potential critical issues\n")
    
    # Group by vulnerability type
    vuln_types = {}
    for finding in all_critical:
        pattern = finding['pattern']
        if pattern not in vuln_types:
            vuln_types[pattern] = []
        vuln_types[pattern].append(finding)
    
    for vuln_type, findings in vuln_types.items():
        print(f"\n=== {vuln_type} ({len(findings)} occurrences) ===")
        for finding in findings[:5]:  # Show first 5 of each type
            print(f"  File: {finding['file']}")
            print(f"  Line {finding['line']}: {finding['code']}")
            print(f"  Matches: {finding['matches']}")
            print()

if __name__ == "__main__":
    main()
