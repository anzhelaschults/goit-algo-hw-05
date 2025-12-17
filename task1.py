class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self. size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]

        if self.table[key_hash] is None:
            self.table[key_hash] = list([key_value])
            return True
        else:
            for pair in self.table[key_hash]: 
                if pair[0] == key: 
                    pair[1] = value
                    return True
            self.table[key_hash].append(key_value)
            return True

    def get(self, key):
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for pair in self.table[key_hash]:  
                if pair[0] == key:
                    return pair[1]
        return None

    def delete(self, key):
        # Find which bucket the key should be in
        key_hash = self.hash_function(key)
        
        # Go through the bucket to find the key
        if self.table[key_hash]:  
            for i in range(len(self.table[key_hash])):
                if self.table[key_hash][i][0] == key: 
                    # Found it - remove it
                    del self.table[key_hash][i]
                    return True
        
        # Didn't find the key
        return False


# My tests
if __name__ == "__main__":
    table = HashTable(5)
    
    print("Testing my hash table implementation\n")
    
    # Add some student data
    table.insert("Anzhela", 95)
    table.insert("Ivan", 87)
    table.insert("Maria", 92)
    table.insert("Petro", 78)
    table.insert("Olena", 88)
    
    print("Added 5 students with their grades")
    print(f"Anzhela's grade: {table.get('Anzhela')}")
    print(f"Ivan's grade: {table.get('Ivan')}")
    print(f"Maria's grade: {table.get('Maria')}")
    
    # Test delete
    print("\nDeleting Ivan from the table...")
    if table.delete("Ivan"):
        print("Ivan deleted successfully")
    print(f"Try to get Ivan's grade:  {table.get('Ivan')}")
    
    # Try deleting something that doesn't exist
    print("\nTrying to delete 'Sergiy' (doesn't exist)...")
    if not table.delete("Sergiy"):
        print("Can't delete - Sergiy is not in the table")
    
    # Change a grade
    print("\nUpdating Anzhela's grade to 98...")
    table.insert("Anzhela", 98)
    print(f"New grade:  {table.get('Anzhela')}")
    
    print("\n--- Final check ---")
    print(f"Anzhela:  {table.get('Anzhela')}")
    print(f"Maria: {table.get('Maria')}")
    print(f"Petro: {table.get('Petro')}")
    print(f"Olena: {table.get('Olena')}")
    print(f"Ivan (deleted): {table.get('Ivan')}")