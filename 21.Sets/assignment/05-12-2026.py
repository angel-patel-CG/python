#1
# num  = {2,4,2,7}
# print(num)

#2
# num = {1,3,5,7}
# print(5 in num)

#3
# num = {2,4,6}
# num.add(8)
# print(num)

#4
# num = {10,20,30,40}
# num.remove(20)
# print(num)

#5
# color = {"red","blue","red","green","blue"}
# print(len(color))

#6
# a = {1,2,3}
# b = {3,4,5}
# print(a|b)

#7
# a = {2,4,6,8}
# b = {1,2,3,4}
# print(a&b)

#8
# a = {1,2,3,4}
# b ={3,4,5}
# print(a-b)

#9
# a = {1,2,3,4}
# b = {3,4,5,6}
# print(a^b)

#10
# a = {5,10,15,20}
# b = {10,25}
# print(a-b)

#11
# setA = {101,102,103,104,105}
# setB = {103,104,105,106}
# print(len(setA & setB))

#12
# a= {1,2,3,4}
# b = {3,4,5,6}
# print(a-b)
# print(b-a)

#13
# name1 = {"Asha","Ben","Dev"}
# name2 = {"Ben","Cara","Dev","Eli"}
# print(len(name1 | name2))

# 14
# str1 = {'python','SQL','Git'}
# str2 = {'python','Git','html'}
# print(str1-str2)

#15
a = {1,2,3,4}
b = {2,3,5}
c = {3,4,6}

d=a&b
e=a&c
f=b&c
g=d|e|f
h=d&e&f
print(g,h)
print(g-h)
