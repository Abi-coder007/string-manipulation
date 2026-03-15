var = "Helllo"
reversed_values = var[::-1]
print(reversed_values)

'''
O/P 
ollleH
'''

#Counting vowels
s = "programmimg"
vowels = 'aeiouAEIOU'
count = sum(1 for ch in s if ch in vowels)
print(count)
'''
O/P 
 3
'''

#palindrome
s = 'templerun'
result = s == s[::-1]
print(result)

'''
O/P 
 False
'''
print(s[::2])

word = "string"
reversed_word = word[::-1]
print(reversed_word)

'''
o/p
gnirts
'''