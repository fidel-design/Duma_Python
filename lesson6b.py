# accessing the function in the module

# method 1
#using import to access the functions
import lesson6a
# access the function
lesson6a.add()
lesson6a.subtract()
lesson6a.multiply()

# method 2
# using from to access the functions
from lesson6a import add, subtract, multiply
# accessing the functions
add()
subtract()
multiply()