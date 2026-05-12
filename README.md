NumPy Array Fundamentals
This repository contains a concise Python script demonstrating the core concepts of NumPy, the fundamental package for scientific computing in Python. It covers array creation, dimensional analysis, and the use of built-in functions for generating structured data.

## Features
1. Array Dimensions (NDArrays)
The script explores the hierarchy of NumPy arrays, illustrating how data is structured from a single point to complex multi-dimensional blocks:

Scalar (0D): A single value.

Vector (1D): A simple list of values.

Matrix (2D): Data organized in rows and columns.

Tensor (3D): A "cube" of data, often used for representing images or volumetric data.

2. Dimension Inspection
Demonstrates the use of the .ndim attribute to programmatically verify the dimensionality of any given array.

3. Automated Array Generation
Efficient ways to create arrays without manual input:

Placeholders: Creating arrays filled with 0s, 1s, or any specific constant using np.zeros(), np.ones(), and np.full().

Numerical Ranges:

np.arange(): Creating sequences with a specific step size.

np.linspace(): Creating sequences with a specific number of elements evenly spaced.

Random Data: Generating arrays with random values between 0 and 1 using np.random.rand().
