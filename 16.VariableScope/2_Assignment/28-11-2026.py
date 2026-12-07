# # 1. Print a Message N Times

# def print_message(message, n):
#     if n == 0:
#         return

#     print(message)
#     print_message(message, n - 1)


# print_message("Hello", 3)


# # 2. Print Even Numbers from 2 to N

# def print_even(n, current=2):
#     if current > n:
#         return

#     print(current, end=" ")
#     print_even(n, current + 2)


# print_even(10)


# # 3. Find the Sum of Odd Numbers from 1 to N

# def sum_odd(n):
#     if n <= 0:
#         return 0

#     if n % 2 == 0:
#         return sum_odd(n - 1)

#     return n + sum_odd(n - 2)


# print(sum_odd(7))


# # 4. Count How Many Times a Digit Appears

# def count_digit(number, target):
#     if number == 0:
#         return 0

#     if number % 10 == target:
#         return 1 + count_digit(number // 10, target)

#     return count_digit(number // 10, target)


# print(count_digit(52525, 5))


# # 5. Find the Product of Digits

# def product_digits(n):
#     if n < 10:
#         return n

#     return (n % 10) * product_digits(n // 10)


# print(product_digits(234))


# # 6. Find the First Digit of a Number

# def first_digit(n):
#     if n < 10:
#         return n

#     return first_digit(n // 10)


# print(first_digit(5837))


# # 7. Check Whether a Number Contains a Digit

# def contains_digit(number, target):
#     if number == 0:
#         return target == 0

#     if number % 10 == target:
#         return True

#     return contains_digit(number // 10, target)


# print(contains_digit(4826, 8))


# # 8. Find the Length of a String

# def string_length(s, index=0):
#     if index == len(s):
#         return 0

#     return 1 + string_length(s, index + 1)


# print(string_length("coding"))


# # 9. Count Vowels in a String

# def count_vowels(s, index=0):
#     if index == len(s):
#         return 0

#     if s[index] in "aeiou":
#         return 1 + count_vowels(s, index + 1)

#     return count_vowels(s, index + 1)


# print(count_vowels("education"))


# # 10. Check Whether a String Is a Palindrome

def is_palindrome(word):
    def check(start, end):
        if start >= end:
            return True

        if word[start] != word[end]:
            return False

        return check(start + 1, end - 1)

    return check(0, len(word) - 1)


print(is_palindrome("level"))



