# goit-algo-hw-05

Task on hash tables and search algorithms

## What I Did

### Task 1 - Adding delete to HashTable
I added a delete method to the HashTable class from the lecture notes. It goes through the bucket, finds the key, and removes it.  Returns True if it found and deleted the key, False if the key wasn't there.

**File:** `task1.py`

**How it works:** The delete method calculates the hash to find the right bucket, then loops through the bucket to find the key-value pair and removes it.

### Task 2 - Binary Search 
Made a binary search function that works with decimal numbers. It returns two things:
- How many iterations it took
- The upper bound (smallest number that's bigger or equal to what we're looking for)

**File:** `task2.py`

**Tests:** I tested it with numbers that exist in the array, numbers between values, and numbers outside the range.

### Task 3 - Comparing Search Algorithms
Compared three algorithms for finding substrings:
- Boyer-Moore
- Knuth-Morris-Pratt (KMP)
- Rabin-Karp

I tested them on two Ukrainian articles about algorithms.

**File:** `task3.py`

## Running the Code

```bash
python3 task1.py
python3 task2.py
python3 task3.py
```

## My Results

### Task 3 Analysis

I picked two search patterns: 
- "алгоритм" - this word appears in both articles
- "абракадабра" - made-up word that doesn't exist

**What I noticed:**

For Article 1:
- When searching for real words, KMP was fastest
- When searching for fake words, Boyer-Moore did better
- Rabin-Karp was slowest in both cases

For Article 2:
- Pretty much the same results
- KMP good for finding real patterns
- Boyer-Moore better when pattern doesn't exist

**Why this happens:**
- KMP builds a prefix table which helps when the pattern actually exists in text
- Boyer-Moore can skip a lot of characters when the pattern isn't there, so it's faster for non-existent patterns
- Rabin-Karp uses hashing which adds extra calculations, making it slower

**My conclusion:** If I know the text probably contains what I'm looking for, I'd use KMP. If I'm checking whether something does NOT exist, Boyer-Moore is better.  Rabin-Karp wasn't the best in my tests but might be good for multiple pattern search.

## Files
- `task1.py` - HashTable with delete
- `task2.py` - Binary search with upper bound
- `task3.py` - String search comparison
- `article1.txt` - Test text 1
- `article2.txt` - Test text 2
