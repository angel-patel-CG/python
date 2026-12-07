# #1.Create a list of five numbers and print the first and last elements.

# numbers = [10,20,30,40,50]
# print(numbers[0] , numbers[-1])



# #2. Create a list of five names. Update the second name.

# names = ["Dhruvi", "Angel", "Pavitra" , "Anvi" , "Dhyani"]

# names[1] = "Sanjana"
# print(names)



# #3. Traverse a list of numbers using a for loop and print each number.

# numbers = [10,20,30,40,50]

# for i in numbers:
#     print(i)


# #4. Add an element using append(), insert(), and extend(). Observe the difference.

# numbers = [10,20,30,40,50]

# numbers.append(7342)
# print(numbers)
# numbers.insert(1,"apple")
# print(numbers)
# numbers.extend([22,33,44])
# print(numbers)


# #5.Remove an element using remove() and pop()

# numbers = [10,20,30,40,50]

# numbers.remove(10)
# numbers.pop(2)

# print(numbers)


# #6. Check whether a given value exists in a list using in.

# numbers = [10,20,30,40,50]

# print(10 in numbers)



# #7. Find the length of a list without manually counting its elements.

# numbers = [10,20,30,40,50]

# print(len(numbers))


# #8. Given a list of ten numbers, print the first five elements using slicing.

# numbers = [10,20,30,40,50,60,700,80,90,100]

# print(numbers[:5])



# #9. Given a list, print every second element using slicing.

# numbers = [10,20,30,40,50,60,700,80,90,100]

# print(numbers[1::2])


# #10. Reverse a list using slicing without changing the original list.

# numbers = [10,20,30,40,50,60,700,80,90,100]

# print(numbers[::-1])


# #11. Create a nested list containing three rows of three numbers. Print the middle element.

# numbers = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(numbers[1][1])


# #12. Traverse a 2D list using nested loops and print it in row-and-column format.


# numbers = [
#     [1,2],
#     [3,4],
#     [5,6]
# ]

# for row in range(len(numbers)):
#     for column in range(len(numbers[0])):
#         print(numbers[row][column], end =" ")
#     print()  



# #13. Create a 2 × 2 matrix and calculate the sum of all its elements.

# numbers = [
#     [1,2],
#     [3,4],
# ]

# add = 0
# for row in range(len(numbers)):
#     for column in range(len(numbers[0])):
#         print(numbers[row][column], end =" ")
#         add +=numbers[row][column]
#     print()  

# print(add)



# #14. Create two 2 × 2 matrices and add them using nested loops.

# numbers = [
#     [1,2],
#     [3,4],
# ]

# add = 0
# for row in range(len(numbers)):
#     for column in range(len(numbers[0])):
#         print(numbers[row][column], end =" ")
#         add +=numbers[row][column]
#     print()  

# print(add)