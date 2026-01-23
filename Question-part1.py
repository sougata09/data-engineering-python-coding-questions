#Reverse a string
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

#count vowel in a word

# vowel = ['a','e','i','o','u']
# word = 'programming'
# vowel_cnt = 0
# for letter in word:
#     if letter in vowel:
#         vowel_cnt += 1
# print(f"total vowel : {vowel_cnt}")
# print(f"total consonant : {len(word) - vowel_cnt}")

#count number of occurance in a word

# charterter = 'g'
# word = 'programming'
# cnt = 0
# for letter in word:
#     if letter == charterter:
#         cnt += 1
# print(f"total occurance : {cnt}")

# write a fibonacci series

fib = [0, 1]
n = 5
for i in range(n):
    fib.append(fib[-2] + fib[-1])
print(', '.join(str(e) for e in fib))

