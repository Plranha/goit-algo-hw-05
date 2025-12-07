class SimpleHashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]  
    
    def hash_function(self, key):
        hash_value = 0
        for char in str(key):
            hash_value += ord(char) 
        return hash_value % self.size  
    
    def insert(self, key, value):
        index = self.hash_function(key)
        
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value) 
                return
        

        self.table[index].append((key, value))
    
    def get(self, key):
        index = self.hash_function(key)
        
        # Шукаємо в ланцюжку (списку)
        for k, v in self.table[index]:
            if k == key:
                return v
        
        raise KeyError(f"Ключ '{key}' не знайдено")
    
    def delete(self, key):
        index = self.hash_function(key)
        
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                return
        
        raise KeyError(f"Ключ '{key}' не знайдено")

hash_table = SimpleHashTable()


hash_table.insert("Анна", "111-222")
hash_table.insert("Богдан", "333-444")
hash_table.insert("Віктор", "555-666")


print("Телефон Анни:", hash_table.get("Анна"))


    