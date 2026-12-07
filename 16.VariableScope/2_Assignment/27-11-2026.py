# # 1. Sum of Digits at Even Positions

# def even_position_sum(n, position=1):
#     if n == 0:
#         return 0

#     digit = n % 10

#     if position % 2 == 0:
#         return digit + even_position_sum(n // 10, position + 1)
#     else:
#         return even_position_sum(n // 10, position + 1)


# print(even_position_sum(583246))


# # 2. Reverse a Number Without Converting It to a String

# def reverse_number(n, rev=0):
#     if n == 0:
#         return rev

#     return reverse_number(n // 10, rev * 10 + n % 10)


# print(reverse_number(4827))


# # 3. Check Whether a String Is a Palindrome

# def palindrome(s, start, end):
#     if start >= end:
#         return True

#     if s[start] != s[end]:
#         return False

#     return palindrome(s, start + 1, end - 1)


# s = "level"
# print(palindrome(s, 0, len(s) - 1))


# # 4. Count a Character in a String

# def count_character(s, ch):
#     if len(s) == 0:
#         return 0

#     if s[0] == ch:
#         return 1 + count_character(s[1:], ch)

#     return count_character(s[1:], ch)


# print(count_character("programming", "m"))


# # 5. Find the Greatest Common Divisor

# def gcd(a, b):
#     if b == 0:
#         return a

#     return gcd(b, a % b)


# print(gcd(48, 18))


# # 6. Check Whether a Number Is a Prime Number

# def is_prime(n, divisor=2):
#     if divisor * divisor > n:
#         return True

#     if n % divisor == 0:
#         return False

#     return is_prime(n, divisor + 1)


# print(is_prime(29))


# # 7. Remove All Occurrences of a Character

# def remove_character(s, ch):
#     if len(s) == 0:
#         return ""

#     if s[0] == ch:
#         return remove_character(s[1:], ch)

#     return s[0] + remove_character(s[1:], ch)


# print(remove_character("mississippi", "s"))


# # 8. Convert a Decimal Number to Binary

# def decimal_to_binary(n):
#     if n < 2:
#         return str(n)

#     return decimal_to_binary(n // 2) + str(n % 2)


# print(decimal_to_binary(13))


# # 9. Check Whether a String Contains Only Digits

# def only_digits(s):
#     if len(s) == 0:
#         return True

#     if s[0] < '0' or s[0] > '9':
#         return False

#     return only_digits(s[1:])


# print(only_digits("50291"))


# # 10. Find the Digital Root

# def digit_sum(n):
#     if n == 0:
#         return 0

#     return n % 10 + digit_sum(n // 10)


# def digital_root(n):
#     if n < 10:
#         return n

#     return digital_root(digit_sum(n))


# print(digital_root(9875))
