import copy
class Sorted:
    def __init__(self, iterable, key = lambda x, y: x > y, reverse = False):
        self.__iterable = iterable
        self.__key = key
        self.__reverse = reverse
        self.__i = 0
        self.__new_list = None

    def __sorted(self):
        # [8, 3, 5, 4, 7]
        self.__new_list = self.__iterable.copy()
        for i in range(1, len(self.__new_list)):
            key = self.__new_list[i]

            j = i - 1
            while j >= 0 and self.__key(self.__new_list[j], key):
                self.__new_list[j+1] = self.__new_list[j]
                j -= 1

            self.__new_list[j + 1] = key

        if self.__reverse:
            self.__new_list = self.__new_list[::-1]

        return self.__new_list

    def __next__(self):
        if self.__new_list is None:
            self.__iterable = self.__sorted()
            
        if self.__i >= len(self.__iterable):
            raise StopIteration
        
        result = self.__new_list[self.__i]
        self.__i += 1
        return result
    
    def __iter__(self):
        return self
    

class WordsEager:
    def __init__(self, words):
        self.__words = words.split()
        self.__i = 0

    def __next__(self):
        if self.__i >= len(self.__words):
            raise StopIteration
        
        result = self.__words[self.__i]
        self.__i += 1

        return result

    def __iter__(self):
        return self
    
# it = WordsEager("a 0   b c")
# print(list(it))

class WordsLazy:
    def __init__(self, words):
        self.__words = words
        self.__start = 0
        self.__stop = 0
        self.__i = 0

    def __next__(self):
        res = []

        if self.__i >= len(self.__words):
            raise StopIteration

        while self.__i < len(self.__words) and self.__words[self.__i] == ' ':
            self.__i += 1

        while self.__i < len(self.__words) and self.__words[self.__i] != ' ':
            res.append(self.__words[self.__i])
            self.__i += 1
        
        return ''.join(res)
    
    def __iter__(self):
        return self
    
it = WordsLazy(" hello, world! ")
# for w in it:
#     print(w)

class Primes:
    def __init__(self, n: int):
        self.__n = n
        self.__count = 0
        self.__start = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.__count >= self.__n:  raise StopIteration

        while self.__count < self.__n:
            if self.__is_prime(self.__start):
                res = self.__start
                self.__count += 1
                self.__start += 1
                return res
                
            self.__start += 1

    def __is_prime(self, ind):
        if ind == 1:  return False

        if ind == 2:
            return True
        
        if ind % 2 == 0:
            return False
        
        for i in range(3, int(ind**0.5) + 1, 2):
            if ind % i == 0:
                return False
        return True
        
# p = Primes(5)
# print(list(p))

def chunked(elems, size):
    length = len(elems)
    counter = 0
    for i in range(0, length, size):
        yield elems[counter: counter + size]
        counter += size

# elems = [i for i in range(7)]
# print(list(chunked(elems, 3)))

def words_generator(text):
    start = 0
    ind = 0
    while len(text) > start and text[start] == ' ':
        start += 1

    res = []

    while len(text) > start:
        res = []

        while len(text) > start and text[start] != ' ':
            res.append(text[start])
            start += 1

        yield ''.join(res)

        while len(text) > start and text[start] == ' ':
            start += 1

# for w in words_generator(" hi there "):
#     print(w)

def prime_in_range(start, stop):
    for i in range(start, stop + 1):
        if is_prime(i):
            yield i

def is_prime(ind):
    if ind == 1:  return False

    if ind == 2:
        return True
        
    if ind % 2 == 0:
        return False
        
    for i in range(3, int(ind**0.5) + 1, 2):
        if ind % i == 0:
            return False
    return True

print(list(prime_in_range(0, 10)))