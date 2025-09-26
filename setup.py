from setuptools import setup, find_packages
import os

# Default packages that are commonly used in ML projects
DEFAULT_PACKAGES = [
    'numpy>=1.19.0',
    'pandas>=1.3.0',
    'scikit-learn>=1.0.0',
    'matplotlib>=3.3.0',
    'seaborn>=0.11.0',
    'jupyter>=1.0.0',
    'flask>=2.0.0',  # If you have web deployment
]

def get_requirements():
    """Safely get requirements from file or use defaults"""
    requirements = []
    
    # Try to read from requirements.txt
    req_files_to_try = ['requirements.txt', 'requirementsbt', 'requirement.txt']
    
    for req_file in req_files_to_try:
        if os.path.exists(req_file):
            print(f"Found requirements file: {req_file}")
            try:
                with open(req_file, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith('#') and line != '-e .':
                            requirements.append(line)
                break  # Use the first found file
            except Exception as e:
                print(f"Error reading {req_file}: {e}")
                continue
    
    # If no requirements found, use defaults
    if not requirements:
        print("No requirements file found. Using default packages.")
        requirements = DEFAULT_PACKAGES
    else:
        print(f"Using {len(requirements)} packages from requirements file")
    
    return requirements

setup(
    name="mlproject",
    version="0.0.1",
    author="Your Name",
    packages=find_packages(),
    install_requires=get_requirements(),
)