import re
import os

class JavaCodeReviewer:
    def __init__(self, code):
        self.code = code
        self.issues = []
    
    def check_naming_conventions(self):
        # Check for uppercase package names
        package_match = re.search(r'package\s+([A-Z])', self.code)
        if package_match:
            self.issues.append("Package name should be lowercase")
        
        # Check for camelCase variables
        var_matches = re.finditer(r'\b(int|String|boolean|double|float|long|char|byte|short)\s+([A-Z][a-zA-Z0-9_]*)\s*[=;]', self.code)
        for match in var_matches:
            var_name = match.group(2)
            if var_name and var_name[0].isupper():
                self.issues.append(f"Variable '{var_name}' should be camelCase")
    
    def check_null_returns(self):
        # Check for methods returning null
        null_returns = re.finditer(r'return\s+null\s*;', self.code)
        for match in null_returns:
            self.issues.append("Method returns null - use Optional instead")
    
    def check_equals_without_hashcode(self):
        has_equals = 'public boolean equals(' in self.code
        has_hashcode = 'public int hashCode(' in self.code
        
        if has_equals and not has_hashcode:
            self.issues.append("Class overrides equals() but not hashCode()")
    
    def review(self):
        self.issues = []
        self.check_naming_conventions()
        self.check_null_returns()
        self.check_equals_without_hashcode()
        return self.issues

def review_file(file_path):
    try:
        with open(file_path, 'r') as file:
            code = file.read()
        
        reviewer = JavaCodeReviewer(code)
        issues = reviewer.review()
        
        print(f"Reviewing {file_path}:")
        if issues:
            for issue in issues:
                print(f"- {issue}")
        else:
            print("No issues found!")
        print()
    except Exception as e:
        print(f"Error reviewing {file_path}: {e}")

# Example usage
if __name__ == "__main__":
    print("Looking for Java files...")
    java_files = [f for f in os.listdir('.') if f.endswith('.java')]
    
    if not java_files:
        print("No Java files found in the current directory.")
    else:
        print(f"Found {len(java_files)} Java files.")
        for file in java_files:
            review_file(file)
    print("Code review bot finished.")