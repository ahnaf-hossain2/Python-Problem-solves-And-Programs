# Two pointer sum check
"""
arr = [10,20,30,40,55]
left = 0
right = len(arr) - 1
Target = int(input())

while left < right:
    current_sum = arr[left] + arr[right]
    if current_sum == Target:
        print ("Found")
        break
    elif current_sum > Target:
        right -= 1
    elif current_sum < Target:
        left += 1
"""

# palindrome

"""
word = "abba"

left = 0
right = len(word) - 1
isPalindrome = True

while left < right:
    if word[left] != word[right]:
        print("Not palindrome")
        isPalindrome = False
        break
    left+= 1
    right-=1

if isPalindrome:
    print("Palindrome")
"""
