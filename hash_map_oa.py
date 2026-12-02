# Name: James Davidson
# OSU Email: james.davidson@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 6
# Due Date: 11/30/2026
# Description: Creates the HashMap class and accompanying methods

from a6_include import (DynamicArray, HashEntry,
                        hash_function_1, hash_function_2)


class HashMap:
    def __init__(self, capacity: int, function) -> None:
        """
        Initialize new HashMap that uses
        quadratic probing for collision resolution
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._buckets = DynamicArray()

        # capacity must be a prime number
        self._capacity = self._next_prime(capacity)
        for _ in range(self._capacity):
            self._buckets.append(None)

        self._hash_function = function
        self._size = 0

    def __str__(self) -> str:
        """
        Override string method to provide more readable output
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        out = ''
        for i in range(self._buckets.length()):
            out += str(i) + ': ' + str(self._buckets[i]) + '\n'
        return out

    def _next_prime(self, capacity: int) -> int:
        """
        Increment from given number to find the closest prime number
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity % 2 == 0:
            capacity += 1

        while not self._is_prime(capacity):
            capacity += 2

        return capacity

    @staticmethod
    def _is_prime(capacity: int) -> bool:
        """
        Determine if given integer is a prime number and return boolean
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity == 2 or capacity == 3:
            return True

        if capacity == 1 or capacity % 2 == 0:
            return False

        factor = 3
        while factor ** 2 <= capacity:
            if capacity % factor == 0:
                return False
            factor += 2

        return True

    def get_size(self) -> int:
        """
        Return size of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._size

    def get_capacity(self) -> int:
        """
        Return capacity of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._capacity

    # ------------------------------------------------------------------ #

    def put(self, key: str, value: object) -> None:
        """
        This method updates a key/value pair in the hash map. If the given key already exists in the hash map, its
        associated value must be replaced with the new value. If the given key is not in the hash map, a new key/value
        pair is added
        """
        # Takes table load and resizes if necessary
        if self.table_load() >= 0.5:
            self.resize_table(self._capacity * 2)
        # Finds and saves destination index, checks the index for the given key
        initial_index = self._hash_function(key) % self._capacity
        index = initial_index
        j = 0
        first_tomb = None
        while self._buckets[index] is not None:
            # If it finds a tombstone it saves the first tombstone index as first tomb, this will be used later if the key is not found
            if self._buckets[index].is_tombstone is True:
                if first_tomb is None:
                    first_tomb = index
            # If the key is found and the index is not a tombstone it updates the value of the index
            if self._buckets[index].key == key and self._buckets[index].is_tombstone is False:
                self._buckets[index].value = value
                return
            j+=1
            index = (initial_index + j * j) % self._capacity
        # Places the new entry at first tomb if the key was not found, otherwise it places it at the appropriate index
        if first_tomb is not None:
            self._buckets[first_tomb] = HashEntry(key, value)
            self._size += 1
        else:
            self._buckets[index] = HashEntry(key, value)
            self._size += 1


    def resize_table(self, new_capacity: int) -> None:
        """
        This method changes the capacity of the underlying table. All active key/value pairs are put into the new
        table, meaning all non-tombstone hash table links are rehashed. First checks that new_capacity is not less than
        the current number of elements in the hash map; if so, the method does nothing. If new_capacity is valid, it
        makes sure it is a prime number; if not, changes it to the next highest prime number.
        """
        # Checks if new capacity is < size, if so exits without doing anything
        if new_capacity < self._size:
            return
        # If capacity is not prime, moves to the next prime
        if self._is_prime(new_capacity) is False:
            new_capacity = self._next_prime(new_capacity)
        # Saves the current buckets as old_buckets, sets capacity to new capacity, and initializes self.buckets as a new DA
        old_buckets = self._buckets
        self._capacity = new_capacity
        self._buckets = DynamicArray()
        # Iterates through self._buckets and appends blank entries
        i = 0
        while i < self._capacity:
            self._buckets.append(None)
            i += 1
        # Reverts size to 0
        self._size = 0
        # Iterates through old buckets and puts all non-tombstone elements to the new hash map buckets
        i = 0
        while i < old_buckets.length():
            if old_buckets[i] is not None and old_buckets[i].is_tombstone is False:
                self.put(old_buckets[i].key, old_buckets[i].value)
            i += 1

    def table_load(self) -> float:
        """
        This method returns the current hash table load factor.
        """
        result = self._size / self._capacity
        return result

    def empty_buckets(self) -> int:
        """
        This method returns the number of empty buckets in the hash table.
        """
        empty_count = 0
        i = 0
        while i < self._buckets.length():
            if self._buckets[i] is None or self._buckets[i].is_tombstone is True:
                empty_count += 1
            i += 1
        return empty_count

    def get(self, key: str) -> object:
        """
        This method returns the value associated with the given key. If the key is not in the hash map,
        the method returns None.
        """

        initial_index = self._hash_function(key) % self._capacity
        index = initial_index
        j = 0
        while self._buckets[index] is not None:
            if self._buckets[index].key == key and self._buckets[index].is_tombstone is False:
                return self._buckets[index].value
            else:
                j += 1
                index = (initial_index + j * j) % self._capacity
        return



    def contains_key(self, key: str) -> bool:
        """
        This method returns True if the given key is in the hash map, otherwise it returns False.
        An empty hash map does not contain any keys.
        """
        initial_index = self._hash_function(key) % self._capacity
        index = initial_index
        j = 0
        while self._buckets[index] is not None:
            if self._buckets[index].key == key and self._buckets[index].is_tombstone is False:
                return True
            else:
                j += 1
                index = (initial_index + j * j) % self._capacity
        return False

    def remove(self, key: str) -> None:
        """
        This method removes the given key and its associated value from the hash map.
        If the key is not in the hash map, the method does nothing
        """
        initial_index = self._hash_function(key) % self._capacity
        index = initial_index
        j = 0
        while self._buckets[index] is not None:
            if self._buckets[index].key == key and self._buckets[index].is_tombstone is False:
                self._buckets[index].is_tombstone = True
                self._size -= 1
                return
            else:
                j += 1
                index = (initial_index + j * j) % self._capacity
        return

    def get_keys_and_values(self) -> DynamicArray:
        """
        This method returns a dynamic array where each index contains a tuple of a key/value pair stored in the hash map.
        """
        new_da = DynamicArray()
        # Iterates through buckets, stores the key and value in a tuple and appends that tuple to the new DA
        i = 0
        while i < self._buckets.length():
            if self._buckets[i] is not None and self._buckets[i].is_tombstone is False:
                result = (self._buckets[i].key, self._buckets[i].value)
                new_da.append(result)
            i += 1
        return new_da

    def clear(self) -> None:
        """
        This method clears the contents of the hash map. It does not change the underlying hash table capacity.
        """

        i = 0
        while i < self._buckets.length():
            self._buckets[i] = None
            i += 1
        self._size = 0

    def __iter__(self):
        """
        Creates iterator dunder method this method enables the hash map to iterate across itself.
        """
        self._index = 0
        return self

    def __next__(self):
        """
        This method will return the next item in the hash map, based on the current location of the iterator.
        """

        while self._index < self._capacity:
            if self._buckets[self._index] is not None and self._buckets[self._index].is_tombstone is False:
                n = self._buckets[self._index]
                self._index += 1
                return n
            else:
                self._index += 1
        raise StopIteration


# ------------------- BASIC TESTING ---------------------------------------- #


if __name__ == "__main__":

    print('\nPDF - put example 1')
    print('-------------------')
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('str' + str(i), i * 100)
        if i % 25 == 24:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - put example 2')
    print('-------------------')
    m = HashMap(41, hash_function_2)
    for i in range(50):
        m.put('str' + str(i // 3), i * 100)
        if i % 10 == 9:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - resize example 1')
    print('----------------------')
    m = HashMap(20, hash_function_1)
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))
    m.resize_table(30)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))

    print('\nPDF - resize example 2')
    print('----------------------')
    m = HashMap(75, hash_function_2)
    keys = [i for i in range(25, 1000, 13)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())

    for capacity in range(111, 1000, 117):
        m.resize_table(capacity)

        if m.table_load() > 0.5:
            print(f'Check that the load factor is acceptable after the call to resize_table().\n'
                  f'Your load factor is {round(m.table_load(), 2)} and should be less than or equal to 0.5')

        m.put('some key', 'some value')
        result = m.contains_key('some key')
        m.remove('some key')

        for key in keys:
            # all inserted keys must be present
            result &= m.contains_key(str(key))
            # NOT inserted keys must be absent
            result &= not m.contains_key(str(key + 1))
        print(capacity, result, m.get_size(), m.get_capacity(), round(m.table_load(), 2))

    print('\nPDF - table_load example 1')
    print('--------------------------')
    m = HashMap(101, hash_function_1)
    print(round(m.table_load(), 2))
    m.put('key1', 10)
    print(round(m.table_load(), 2))
    m.put('key2', 20)
    print(round(m.table_load(), 2))
    m.put('key1', 30)
    print(round(m.table_load(), 2))

    print('\nPDF - table_load example 2')
    print('--------------------------')
    m = HashMap(53, hash_function_1)
    for i in range(50):
        m.put('key' + str(i), i * 100)
        if i % 10 == 0:
            print(round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - empty_buckets example 1')
    print('-----------------------------')
    m = HashMap(101, hash_function_1)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 30)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key4', 40)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print('\nPDF - empty_buckets example 2')
    print('-----------------------------')
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('key' + str(i), i * 100)
        if i % 30 == 0:
            print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print('\nPDF - get example 1')
    print('-------------------')
    m = HashMap(31, hash_function_1)
    print(m.get('key'))
    m.put('key1', 10)
    print(m.get('key1'))

    print('\nPDF - get example 2')
    print('-------------------')
    m = HashMap(151, hash_function_2)
    for i in range(200, 300, 7):
        m.put(str(i), i * 10)
    print(m.get_size(), m.get_capacity())
    for i in range(200, 300, 21):
        print(i, m.get(str(i)), m.get(str(i)) == i * 10)
        print(i + 1, m.get(str(i + 1)), m.get(str(i + 1)) == (i + 1) * 10)

    print('\nPDF - contains_key example 1')
    print('----------------------------')
    m = HashMap(11, hash_function_1)
    print(m.contains_key('key1'))
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key3', 30)
    print(m.contains_key('key1'))
    print(m.contains_key('key4'))
    print(m.contains_key('key2'))
    print(m.contains_key('key3'))
    m.remove('key3')
    print(m.contains_key('key3'))

    print('\nPDF - contains_key example 2')
    print('----------------------------')
    m = HashMap(79, hash_function_2)
    keys = [i for i in range(1, 1000, 20)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())
    result = True
    for key in keys:
        # all inserted keys must be present
        result &= m.contains_key(str(key))
        # NOT inserted keys must be absent
        result &= not m.contains_key(str(key + 1))
    print(result)

    print('\nPDF - remove example 1')
    print('----------------------')
    m = HashMap(53, hash_function_1)
    print(m.get('key1'))
    m.put('key1', 10)
    print(m.get('key1'))
    m.remove('key1')
    print(m.get('key1'))
    m.remove('key4')

    print('\nPDF - get_keys_and_values example 1')
    print('------------------------')
    m = HashMap(11, hash_function_2)
    for i in range(1, 6):
        m.put(str(i), str(i * 10))
    print(m.get_keys_and_values())

    m.resize_table(2)
    print(m.get_keys_and_values())

    m.put('20', '200')
    m.remove('1')
    m.resize_table(12)
    print(m.get_keys_and_values())

    print('\nPDF - clear example 1')
    print('---------------------')
    m = HashMap(101, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key1', 30)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print('\nPDF - clear example 2')
    print('---------------------')
    m = HashMap(53, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.get_size(), m.get_capacity())
    m.resize_table(100)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print('\nPDF - __iter__(), __next__() example 1')
    print('---------------------')
    m = HashMap(10, hash_function_1)
    for i in range(5):
        m.put(str(i), str(i * 10))
    print(m)
    for item in m:
        print('K:', item.key, 'V:', item.value)

    print('\nPDF - __iter__(), __next__() example 2')
    print('---------------------')
    m = HashMap(10, hash_function_2)
    for i in range(5):
        m.put(str(i), str(i * 24))
    m.remove('0')
    m.remove('4')
    print(m)
    for item in m:
        print('K:', item.key, 'V:', item.value)
