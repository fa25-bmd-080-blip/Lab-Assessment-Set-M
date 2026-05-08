#1- Given a=[1,2,4,2,5,2,6], remove all 2s and print the final list.
a = [1, 2, 4, 2, 5, 2, 6]
print("Original list:", a)
b = [0] * len(a)
j = 0
for i in range(len(a)):
    if a[i] != 2:
        b[j] = a[i]
        j = j + 1
print("After removing 2s:", b[:j])

#2- Given nums=[9,2,11,7,11,3], find the second largest distinct value using loops.
n = [9, 2, 11, 7, 11, 3]
print("List:", n)
l = -999999
s = -999999
for i in range(len(n)):
    x = n[i]
    if x > l:
        if x != l:
            s = l
        l = x
    elif x > s and x != l:
        s = x
print("Second largest:", s)

#3- Given a=[10,20,30,40,50], rotate left by 1: result should be [20,30,40,50,10].
a = [10, 20, 30, 40, 50]
print("Original list:", a)
t = a[0]
i = 0
while i < len(a) - 1:
    a[i] = a[i + 1]
    i = i + 1
a[i] = t
print("After rotation:", a)

#4- Given a=[1,2,3,4,5], insert value 99 at index k (input k). Do not use insert().
a = [1, 2, 3, 4, 5]
print("List:", a)
k = int(input("Enter index k: "))
v = 99
b = [0] * (len(a) + 1)
for i in range(len(b)):
    if i < k:
        b[i] = a[i]
    elif i == k:
        b[i] = v
    else:
        b[i] = a[i - 1]
print("New list:", b)

#5- Given a=[5,6,7,8,9,10], delete the element at index k using shifting + final pop(). (You may use pop() only once at the end.)
a = [5, 6, 7, 8, 9, 10]
print("List:", a)
k = int(input("Enter index to delete: "))
b = [0] * (len(a) - 1)
j = 0
for i in range(len(a)):
    if i != k:
        b[j] = a[i]
        j = j + 1
print("After deletion:", b)

#6- Input a line of text. Split into words. Print the longest word and its length. (If tie, print the first longest.)
s = input("Enter a sentence: ")
w = ""
m = ""
for i in range(len(s)):
    if s[i] != ' ':
        w = w + s[i]
    else:
        if len(w) > len(m):
            m = w
        w = ""
if len(w) > len(m):
    m = w
print("Longest word:", m)
print("Length:", len(m))
#7- Given a sentence, split into words, then join using " | " as separator and print.
s = input("Enter a sentence: ")
r = ""
w = ""
for i in range(len(s)):
    if s[i] != ' ':
        w = w + s[i]
    else:
        if r == "":
            r = w
        else:
            r = r + " | " + w
        w = ""
if w != "":
    if r == "":
        r = w
    else:
        r = r + " | " + w
print("Result:", r)

#8- Given a=[3,3,2,3,1,2,4,4], create a new list of unique elements preserving order. Expected: [3,2,1,4].
a = [3, 3, 2, 3, 1, 2, 4, 4]
print("Original list:", a)
b = [0] * len(a)
c = 0
for i in range(len(a)):
    f = 0
    for j in range(c):
        if b[j] == a[i]:
            f = 1
            break
    if f == 0:
        b[c] = a[i]
        c = c + 1
print("Unique list:", b[:c])

#9- Given a=[1,1,1,2,2,3,4,4], print each distinct value with its frequency. (You may use a helper list to track which values were already printed)
a = [1, 1, 1, 2, 2, 3, 4, 4]
print("List:", a)
n = len(a)
for i in range(n):
    f = 0

    for k in range(i):
        if a[k] == a[i]:
            f = 1
            break

    if f == 1:
        continue

    c = 0
    for j in range(n):
        if a[j] == a[i]:
            c = c + 1

    print("Value:",a[i], "->", c)

#10- Sort a=[8,3,5,2,9,1] in ascending order using bubble sort (no sort()).
a = [8, 3, 5, 2, 9, 1]
print("Original list:", a)
n = len(a)
for i in range(n):
    m = i
    for j in range(i + 1, n):
        if a[j] < a[m]:
            m = j
    t = a[i]
    a[i] = a[m]
    a[m] = t
print("Sorted list:", a)