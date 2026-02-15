def gcdOfStrings(str1: str, str2: str) -> str:
    # handle the base case
    if (str1 + str2 != str2 + str1): return ''
    a = len(str1)
    b = len(str2)

    # loop (divide) until you find the 
    # highest common factor (length of string) 
    # like we did in maths
    while (b):
        temp = b
        b = a % b
        a = temp
    
    return str1[0:a]


if __name__ == '__main__':
    print(gcdOfStrings('ABABAB','ABAB'))
    print()
    print(gcdOfStrings('ABCABC','ABC'))
    print()
    print(gcdOfStrings('ABCABCABC','ABCABCABC'))