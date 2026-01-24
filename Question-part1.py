#1. Reverse a string
# original_str = "Hello"
# print(f"original_str: {original_str}")
# reversed_str = original_str[::-1]
# print(f"reversed_str: {reversed_str}")

# original_str = "Hello"
# reversed_str = ""
# i = len(original_str) - 1
# while(i>=0):
#     reversed_str += original_str[i]
#     i = i-1
# print(f"original_str: {original_str}")
# print(f"reversed_str: {reversed_str}")

#2. count vowel in a word

# vowel = ['a','e','i','o','u']
# word = 'programming'
# vowel_cnt = 0
# for letter in word:
#     if letter in vowel:
#         vowel_cnt += 1
# print(f"total vowel : {vowel_cnt}")
# print(f"total consonant : {len(word) - vowel_cnt}")

#3. count number of occurance in a word

# charterter = 'g'
# word = 'programming'
# cnt = 0
# for letter in word:
#     if letter == charterter:
#         cnt += 1
# print(f"total occurance : {cnt}")

#4. write a fibonacci series

# fib = [0, 1]
# n = 5
# for i in range(n):
#     fib.append(fib[-2] + fib[-1])
# print(', '.join(str(e) for e in fib))

#5. min and max, middle from a list 

# num_lst = [12, 4 ,2, 67, 89, 3, 90, 89]
# min = num_lst[0]
# max = num_lst[0]
# mid_idx = int(len(num_lst)/2)
# for num in num_lst:
#     if num < min:
#         min = num
#     if num > max:
#         max = num
# print(f"min : {min}, max : {max}, middle : {num_lst[mid_idx]}")

#6. concate two list
# lst_1 = [2,1,4,5,4]
# lst_2 = [7,78,0,3]
# lst_1.extend(lst_2)
# print(f"lst_1 : {lst_1}")
# print(f"lst_2 : {lst_2}")
# print(f"lst_full : {lst_1}")

#7. anagram 

# str1 = 'Listen'
# str2 = 'Silent'

# str1 = str1.replace(' ', '').upper()
# str2 = str2.replace(' ', '').upper()
# if sorted(str1) == sorted(str2):
#     print(f"True")
# else:
#     print(f"False")

#8. palindrome

# str1 = 'kayaak'
# if str1.lower() == str1.lower()[::-1]:
#     print(f"True")
# else:
#     print(f"False")

#9. counting digits, letters, spaces

# import re
# name = 'python is 1'
# digitCount = re.sub("[^0-9]", "", name)
# letterCount = re.sub("[^a-zA-Z]", "", name)
# spaceCount = re.sub("[^ \s]", "", name)
# print(f"digitCount : {digitCount}, : {len(digitCount)} ")
# print(f"letterCount : {letterCount}, : {len(letterCount)} ")
# print(f"spaceCount : {spaceCount}, : {len(spaceCount)} ")

#10. first prime number

def isPrime(num):
    for i in range(2, int(num/2)+1):
        if(num%i==0):
            return False
    return True

def prime_generator(n):
    num = 2
    while n:
        if isPrime(num):
            yield num
            n-=1
        num+=1

x = 5
it = prime_generator(x)
for e in it:
    print(e, end=" ")