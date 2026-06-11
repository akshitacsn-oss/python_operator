# 1. Find the sum of 15 and 20
num1 = 15
num2 = 20
Sum = num1 + num2
print("The Sum is :", Sum)

# 2. Find the difference between 50 and 18
num3 = 50
num4 = 18
Diff = num3 - num4
print("The Difference is :", Diff)

# 3. Find the product of 5 and 7
num5 = 5
num6 = 7
Prod = num5 * num6
print("The Product is :", Prod)

# 4. Find the remainder when 5000 is divided by 2
num7 = 5000
Rem = num7 % 2
print("The Remainder is :", Rem)

# 5. Find the square of 12 using the power operator
num8 = 12
Square = num8 ** 2
print("The Square is :", Square)

# 6. Find the cube of 5 using the power operator
num9 = 5
Cube = num9 ** 3
print("The Cube is :", Cube)

# 7. Find the floor division result when 29 is divided by 5
num10 = 29
num11 = 5
Floor = num10 // num11
print("The Floor Division is :", Floor)

# 9. Check whether 10 is greater than 5
num12 = 10
num13 = 5
print("10 > 5 :", num12 > num13)

# 10. Check whether 15 is less than 25
num14 = 15
num15 = 25
print("15 < 25 :", num14 < num15)

# 11. Check whether 20 is equal to 20
num16 = 20
num17 = 20
print("20 == 20 :", num16 == num17)

# 12. Check whether 30 is not equal to 10
num18 = 30
num19 = 10
print("30 != 10 :", num18 != num19)

# 13. Check whether 45 is greater than or equal to 40
num20 = 45
num21 = 40
print("45 >= 40 :", num20 >= num21)

# 14. Check whether 8 is less than or equal to 3
num22 = 8
num23 = 3
print("8 <= 3 :", num22 <= num23)

# 15. Check the result of True and False
a1 = 20
b1 = 20
c1 = 15
print("Is the result true or false ?", a1==b1 and a1<c1)

# 16. Check the result of True or False
a2 = 10
b2 = 10
c2 = 89
print("Is the result true or false ?", a2==b2 and c2<a2)

# 17. Check the result of not True
val1 = 30
val2 = 40
checking = val1 < val2
print(not(True))

# 18. Check the result of not False
val3 = 30
val4 = 40
check = val3 > val4              
print(not(False))

# 4. ASSIGNMENT OPERATORS

# Start with x = 10 and increase its value by 5
x1 = 10
x1 += 5
print("x = 10, increased by 5 :", x1)

# Start with x = 20 and decrease its value by 4
x2 = 20
x2 -= 4
print("x = 20, decreased by 4 :", x2)

# Start with x = 6 and multiply it by 3
x3 = 6
x3 *= 3
print("x = 6, multiplied by 3 :", x3)

# Start with x = 40 and divide it by 2
x4 = 40
x4 /= 2
print("x = 40, divided by 2 :", x4)

# Start with x = 5 and raise it to the power 2
x5 = 5
x5 **= 2
print("x = 5, raised to power 2 :", x5)

# Start with x = 20 and divide by 3 to find the remainder
x6 = 20
x6 %= 3
print("x = 20, remainder when divided by 3 :", x6)


# 5. IDENTITY OPERATORS

# Check whether a = 10 and b = 10 are the same object using is
a1 = 10
b1 = 10
print("a=10 and b=10 same object :", a1 is b1)

# Check whether a = [1,2,3] and b = [1,2,3] are the same object using is
a2 = [1, 2, 3]
b2 = [1, 2, 3]
print("a=[1,2,3] and b=[1,2,3] same object :", a2 is b2)

# Check whether a and b are not the same object using is not
a3 = [1, 2, 3]
b3 = [1, 2, 3]
print("a and b are not the same object :", a3 is not b3)


# 6. MEMBERSHIP OPERATORS

# Check whether 'a' is present in "apple"
str1 = "apple"
print("'a' is present in 'apple' :", 'a' in str1)

# Check whether 'x' is not present in "python"
str2 = "python"
print("'x' is not present in 'python' :", 'x' not in str2)

# Check whether 3 is present in [1,2,3,4,5]
list1 = [1, 2, 3, 4, 5]
print("3 is present in [1,2,3,4,5] :", 3 in list1)


# 7. BITWISE OPERATORS

# Q7a) 45 & 54 (Bitwise AND)
num1 = 45
num2 = 54
BitwiseAnd = num1 & num2
print("45 & 54 (Bitwise AND) :", BitwiseAnd)

# Q7b) 45 | 54 (Bitwise OR)
num3 = 45
num4 = 54
BitwiseOr = num3 | num4
print("45 | 54 (Bitwise OR) :", BitwiseOr)


# 8. WALRUS OPERATOR

# Walrus operator (:=) assigns and uses value in one line
# Example 1: with a number
print("Walrus with number:")
if (n := 10) > 5:
    print("n =", n, "is greater than 5")

# Example 2: with length of a list
print("Walrus with list length:")
mylist = [1, 2, 3, 4, 5]
if (length := len(mylist)) > 3:
    print("List length =", length, "which is greater than 3")

# Example 3: with a string
print("Walrus with string:")
if (name := "Hello Python") :
    print("The string is :", name)

# Example 4: with calculation
print("Walrus with calculation:")
if (result := 20 * 5) > 50:
    print("Result =", result, "is greater than 50")

