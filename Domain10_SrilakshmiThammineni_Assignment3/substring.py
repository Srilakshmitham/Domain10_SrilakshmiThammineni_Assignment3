def check_substring(s1: str, s2: str) -> bool:
    return s2 in s1

print(check_substring("hello world", "world"))
print(check_substring("hello world", "python")) 
