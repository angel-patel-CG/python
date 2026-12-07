##1

# square = lambda number: number * number

# print(square(5))

##2

# check_num = lambda a:"positive" if a > 0 else "negative" if a>0 else "zero"

# print(check_num(0))


##3

# n =int(input("enter your marks: "))

# marks = lambda a:"A" if a > 90 else "B" if a>75 else "Pass" if a> 35 else "Fail"

# print(marks(n))


##4

# n =int(input("enter your marks: "))

# number = lambda a:"Even" if a%2 == 0 else "Odd"

# print(number(n))


##5

# words = ["apple", "kiwi", "banana", "fig"]

# result = sorted(words, key=lambda word: len(word))

# print(result)


## reverseeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee


# words = ["apple", "kiwi", "banana", "fig"]

# result = sorted(
#     words,
#     key=lambda word: len(word),
#     reverse=True    ###reverse is used as keyword (only for this function)
# )

# print(result)


##6

# numbers = [23, 15, 42, 31, 18]

# result = sorted(numbers, key=lambda n: n % 10)  ###Python sorts the numbers based on their last digits.

# print(result)


##7

# words = ["apple", "banana", "cat", "dog"]

# result = sorted(words, key=lambda word: word[-1])

# print(result)