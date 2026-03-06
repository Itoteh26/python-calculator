# Simple Calculator 
# 
# 1. Ask user for first number (float)
num1 = int(input('Input first digit: '))
# 2. Ask user for second number (float)
num2 = int(input('Input second digit: '))
# 3. Ask user for operation (+, -, *, /)
op = input('input operation +, -, /, *, **,: ')
# 4. Use if/elif/else to perform the correct operation
if op == '+':
    print(f'{num1} + {num2} = {num1 + num2}')
elif op == '-':
    print(f'{num1} - {num2} = {num1 - num2}')
elif op == '*':
    print(f'{num1} * {num2} = {num1 * num2}')
elif op == '**':
    print(f'{num1} ** {num2} = {num1 ** num2}')
elif op == '/':
# 5. Handle division by zero (if second number is 0)
    if num2 != 0:
# 6. Print the result       
        print(f'{num1} / {num2} = {num1 / num2}')
# 7. If invalid operator, print error message
    else:
        print('Invalid operator')