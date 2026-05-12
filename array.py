# to use any library we need to import it first
import numpy as np
# we are going to discuss array and it's dimensions
# scalear array i.e an array that have only one value
scalear_array = np.array(5)
# 1 dimensional array just like a list
one_dimensional_array = np.array([1, 2, 3, 4, 5])
# 2 dimensional array just like a matrix
two_dimensional_array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# 3 dimensional array just like a cube
three_dimensional_array = np.array([[[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[10, 11, 12], [
                                   13, 14, 15], [16, 17, 18]], [[19, 20, 21], [22, 23, 24], [25, 26, 27]]])

# how we can check the dimensions of an array we can use .ndim attribute
print("Scalear array dimensions:", scalear_array.ndim)
print("One dimensional array dimensions:", one_dimensional_array.ndim)
print("Two dimensional array dimensions:", two_dimensional_array.ndim)
print("Three dimensional array dimensions:", three_dimensional_array.ndim)

######################### Part 2 ############################
# now we will create arrays using the built_in functions of numpy like an array contains zeros, ones, and a specific number etc
# array of zeros
zeroes_array = np.zeros((2, 3))
# array of ones
ones_array = np.ones((3, 4))
# array of a specific number
# syntax: specific_number_array = np.full((dimension), fill_value)
specific_number_array = np.full((2, 3), 4)
# also we can use by using ones, and zeros for specific number array
specific_number_array_using_ones = np.ones((2, 3)) * 4
specific_number_array_using_zeros = np.zeros((2, 3)) + 4
# create an array using arange function
# syntax: arange_array = np.arange(start, stop, step)
arange_array = np.arange(0, 10, 2)
# create an array using linspace function
# syntax: linspace_array = np.linspace(start, stop, num)
linspace_array = np.linspace(0, 10, 5)
# create an array using random function
# syntax: random_array = np.random.rand(dimension)
random_array = np.random.rand(2, 3)
