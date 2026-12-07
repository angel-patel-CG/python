# #1

# numbers = [10, 20, 30]

# results = numbers.append(40)

# print(results,numbers)
# # [10, 20, 30, 40]


# #2

# numbers = [10, 20]
# results = numbers.append([30, 40])

# print(results,numbers)
# # [10, 20, [30, 40]]



# #3

# fruits = ["apple", "mango", "pineapple", "dragonfruit"]

# fruits.insert(3, "banana")

# print(fruits)



# #4

# numbers = [10, 20]

# results = numbers.extend([30, 40])

# print(results,numbers)  # merge the list



# #5  Difference between append() and extend()

# a = [1, 2]
# a.append([3, 4])
# print(a)  # [1, 2, [3, 4]] Do not merge the list

# b = [1, 2]
# b.extend([3, 4])
# print(b)  # [1, 2, 3, 4] merge the list



# #6

# numbers = [10, 20, 30, 20]

# numbers.remove(20)
# numbers.remove(20)

# print(numbers)
# # [10, 30, 20] ek baar me ek hi 20 remove hogaaa


# #7

# numbers = [10, 20, 30, 40]

# last_value = numbers.pop()
# print(last_value)  # 40
# print(numbers)     # [10, 20, 30]

# removed_value = numbers.pop(1)
# print(removed_value)  # 20
# print(numbers)        # [10, 30]



# #8

# numbers = [10, 20, 30, 40]

# del numbers[0:4:2]

# print(numbers)
# # [10, 30, 40]



# #9

# numbers = [10, 20, 30]

# numbers.clear()

# print(numbers)
# # []



# #10

# numbers = [10, 20, 30, 20]

# counting = numbers.count(20)

# print(counting)


# #11

# numbers = [10, 20, 30, 20]

# counting = numbers.index(20)

# print(counting)



# #12

# numbers = [10, 20, 30, 20]

# counting = numbers.sort()

# print(numbers)



# #13

# numbers = [10, 20, 30, 20]

# counting = numbers.sort()
# numbers.reverse()

# print(numbers)


# #14

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for row in range(len(matrix)):
#     for column in range(len(matrix[0])):
#         print(matrix[column][row])
#     print()

# #orrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr

# for column in range(len(matrix[0])):
#     for row in range(len(matrix)):
#         print(matrix[row][column])
#     print()  
  



# #15 shallow copyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy

# import copy

# numbers =  [30,20,[10,30],40]
# newlist = numbers.copy()
# newlist[1]= 70
# newlist[2][0] = 50
# print(numbers)
# print(newlist)




#16 deep copyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy

# import copy

# numbers = [30, 20, [10, 30], 40]
# newlist = copy.deepcopy(numbers)

# newlist[1] = 70
# newlist[2][0] = 50

# print(numbers)  # [30, 20, [10, 30], 40]
# print(newlist)  # [30, 70, [50, 30], 40]