import timeit

# Boyer-Moore algorithm
def boyer_moore(text, pattern):
    m = len(pattern)
    n = len(text)
    
    if m > n:
        return -1
    
    # Build bad character table
    bad_char = {}
    for i in range(m):
        bad_char[pattern[i]] = i
    
    s = 0  # shift of the pattern
    while s <= n - m:
        j = m - 1
        
        while j >= 0 and pattern[j] == text[s + j]:  
            j -= 1
        
        if j < 0:
            return s  # Found
        else:
            # Shift pattern
            char = text[s + j]
            s += max(1, j - bad_char. get(char, -1))
    
    return -1


# Knuth-Morris-Pratt algorithm
def kmp_search(text, pattern):
    m = len(pattern)
    n = len(text)
    
    # Build prefix table
    lps = [0] * m
    j = 0
    
    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        lps[i] = j
    
    # Search
    i = 0
    j = 0
    while i < n: 
        if pattern[j] == text[i]:  
            i += 1
            j += 1
        
        if j == m:
            return i - j  # Found
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    
    return -1


# Rabin-Karp algorithm
def rabin_karp(text, pattern):
    d = 256  # number of characters
    q = 101  # prime number
    m = len(pattern)
    n = len(text)
    p = 0  # hash for pattern
    t = 0  # hash for text
    h = 1
    
    # Calculate h = d^(m-1) % q
    for i in range(m - 1):
        h = (h * d) % q
    
    # Calculate initial hash values
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q
    
    # Slide pattern over text
    for i in range(n - m + 1):
        if p == t:
            # Check characters one by one
            if text[i: i + m] == pattern:
                return i  # Found
        
        # Calculate hash for next window
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            if t < 0:
                t = t + q
    
    return -1


# Read files with correct encoding
def read_file(filename):
    try:
        with open(filename, 'r', encoding='cp1251') as f:
            return f.read()
    except: 
        # Try different encoding if cp1251 doesn't work
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()


# Testing
if __name__ == "__main__":
    # Read both articles
    article1 = read_file('article1.txt')
    article2 = read_file('article2.txt')
    
    print("Files loaded successfully!")
    print(f"Article 1 length: {len(article1)} characters")
    print(f"Article 2 length: {len(article2)} characters")
    print()
    
    # Choose substrings to search
    # Existing substring (from article 1)
    existing_pattern = "алгоритм"
    
    # Made up substring
    fake_pattern = "абракадабра"
    
    print(f"Searching for:  '{existing_pattern}' (exists)")
    print(f"Searching for: '{fake_pattern}' (doesn't exist)")
    print("\n" + "="*60)
    
    # Test on Article 1
    print("\n### ARTICLE 1 ###\n")
    
    print(f"Pattern: '{existing_pattern}'")
    time_bm = timeit.timeit(lambda: boyer_moore(article1, existing_pattern), number=100)
    time_kmp = timeit.timeit(lambda: kmp_search(article1, existing_pattern), number=100)
    time_rk = timeit.timeit(lambda: rabin_karp(article1, existing_pattern), number=100)
    
    print(f"  Boyer-Moore:  {time_bm:.6f} sec")
    print(f"  KMP:          {time_kmp:.6f} sec")
    print(f"  Rabin-Karp:   {time_rk:.6f} sec")
    
    print(f"\nPattern: '{fake_pattern}'")
    time_bm = timeit.timeit(lambda: boyer_moore(article1, fake_pattern), number=100)
    time_kmp = timeit.timeit(lambda: kmp_search(article1, fake_pattern), number=100)
    time_rk = timeit.timeit(lambda: rabin_karp(article1, fake_pattern), number=100)
    
    print(f"  Boyer-Moore:  {time_bm:.6f} sec")
    print(f"  KMP:          {time_kmp:.6f} sec")
    print(f"  Rabin-Karp:   {time_rk:.6f} sec")
    
    # Test on Article 2
    print("\n### ARTICLE 2 ###\n")
    
    print(f"Pattern: '{existing_pattern}'")
    time_bm = timeit.timeit(lambda: boyer_moore(article2, existing_pattern), number=100)
    time_kmp = timeit.timeit(lambda: kmp_search(article2, existing_pattern), number=100)
    time_rk = timeit.timeit(lambda: rabin_karp(article2, existing_pattern), number=100)
    
    print(f"  Boyer-Moore:  {time_bm:.6f} sec")
    print(f"  KMP:          {time_kmp:.6f} sec")
    print(f"  Rabin-Karp:   {time_rk:.6f} sec")
    
    print(f"\nPattern: '{fake_pattern}'")
    time_bm = timeit.timeit(lambda: boyer_moore(article2, fake_pattern), number=100)
    time_kmp = timeit.timeit(lambda: kmp_search(article2, fake_pattern), number=100)
    time_rk = timeit.timeit(lambda: rabin_karp(article2, fake_pattern), number=100)
    
    print(f"  Boyer-Moore:  {time_bm:.6f} sec")
    print(f"  KMP:          {time_kmp:.6f} sec")
    print(f"  Rabin-Karp:   {time_rk:.6f} sec")
    
    print("\n" + "="*60)
    print("\nConclusion:  Based on my tests, I need to compare the times")
    print("and determine which algorithm was fastest for each case.")