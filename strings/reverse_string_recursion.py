"""
Problem: Reverse a string using recursion
Author: Kavya Onti
"""

def reverse_string(s):
    if s == "":
        return ""
    return reverse_string(s[1:]) + s[0]


if __name__ == "__main__":
    print(reverse_string("kavya"))