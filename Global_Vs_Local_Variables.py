# Author: Sahil
# Local Vs Global Variables

x = 4  # Global variable (accessible anywhere in the file)

print("Global variable initially =", x)


def Real_working():
    ''' 
    Now Basically python uses the rule LEGB to do the interpretaion of the
    variables when you call it in the program 
    (You can access this by help(Real_working))    
    ''' #Doc 
    pass
     

def local():
    # Variables defined inside a function are local and not accessible outside
    
    # If we want to modify the global variable 'x' inside this function,
    # we need to uncomment the line below:
    # global x  
    
    x = 5   # Local variable (different from the global x)
    y = 20  # Local variable
    print("The value of Local variable is =", x)

local()

print("The value of Global variable is =", x)

# help(Real_working) Uncomment to use it

try:
    print(y)  # This will give an error (y is local to the function)
except NameError:
    print("y is a local variable and cannot be accessed outside the function")
