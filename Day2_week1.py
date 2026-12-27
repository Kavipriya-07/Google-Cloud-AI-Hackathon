import sys

print("--- Python Environment Details ---")
print("Python Version:", sys.version)
print("Python Location:", sys.executable)

libraries = ["numpy", "pandas", "matplotlib"]

print("\n--- Library Verification ---")

for library in libraries:
    try:
        __import__(library)
        print(library, "is installed successfully")
    except ImportError:
        print(library, "is not installed")
