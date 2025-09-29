# Mahfuza Siddiqua
# 1001629653
# October 29, 2024
# OS: Windows with WSL

"""
* Name your document as [netid]_LAB3.py where netid is your UTA netid. 
* It is suggested to use Python 3.6.2 or later. 
* You should only need to use the ‘os’ package.

* Input is RPN
* Output is the calculated result of the expression

* Use Python to create a simple calculator that accepts Reverse Polish Notation (RPN) and displays the final answer (Intermediate steps or results need not be displayed).
* It only accepts 4 operators “+”, “-“, “*”, “/”.
* Input numbers will be single digits.
        The input will be in postfix notation. 
        The input will be provided in a text file called input_RPN.txt.
        Your program should not ask the user for any input.
        There will be one RPN expression in each line.
        Each digit and symbol will be space delimited.
* Your code should be able to read the file and print the result for each RPN in a new line.
    Example of RPN: 4 2 + and your output should be 6. This is a simple expression. More complex algebraic notations will be used to test your program like the one below.
    Example algebraic notation: ( 4 + 2 * 5 ) / ( 1 + 3 * 2 )
    Translated into RPN: 4 2 5 * + 1 3 2 * + /
* Your code should be able to read the input file from the same folder (which has your .py file). 
  Do not hard code the path to the file in your laptop/desktop. Use os to get the path and read the input file.
"""

import os

# Method to take a postfix notation input and calculate the result
def RPN_calculator(RPN_expression):
    
    stack = []  # Stack to hold numbers
    RPN_expression = RPN_expression.split() # Split the expression into individual elements/tokens

    for element in RPN_expression:

        # If element is a number (operand), push to stack
            #if element.isdigit(): # Note: This one only finds positive numbers
        if element not in '/*-+':
            stack.append(int(element))
        
        # Pop the rightmost element and the one after it
        else:
            right_element = stack.pop()
            left_element = stack.pop()

            if element == '+':
                stack.append(left_element + right_element) # Addition

            elif element == '-':
                stack.append(left_element - right_element) # Subtraction

            elif element == '*':
                stack.append(left_element * right_element) # Multiplication

            elif element == '/':
                stack.append(left_element / right_element) # Division
    
    # Return the result
    return stack.pop()


# Get the path to the input file using the current working directory
RPN_file = 'input_RPN.txt'
current_dir = os.getcwd()

RPN_file_path = os.path.join(current_dir, RPN_file)

# Read the input file line by line and store them in a list called "lines"
with open(RPN_file_path, 'r') as file:
    lines = file.readlines()
    
# Note: These lines are to check if the file is being read correctly (uncomment to use)
# for line in lines:  
#     print(line.strip())

results_list = [] # list to hold the evaluated results of the RPN expressions line by line

# Go through each line and evaluate the postfix expression
for line in lines:
    RPN_expression = line.strip() # Remove newline character
    result = RPN_calculator(RPN_expression) # Call RPN_calculator method to evaluate expression
    results_list.append(result) # Add the result to the list of results

# Print each result in a new line
for result in results_list:
    print(result)