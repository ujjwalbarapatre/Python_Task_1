# Two examples of each datatypes in python

# 1 INTEGER
int_example1 = 42
print('int_example1 value is =', int_example1, 'and int_example1 type is', type(int_example1))
int_example2 = -7
print('int_example2 value is =', int_example2, 'and int_example2 type is', type(int_example2))

# 2 FLOAT
float_example1 = 5.55
print('float_example1 value is =', float_example1, 'and float_example1 type is', type(float_example1))
float_example2 = -0.001
print('float_example2 value is =', float_example2, 'and float_example2 type is', type(float_example2))

# 3 STRING
string_example1 = "Hello, World!"
print('string_example1 value is =', string_example1, 'and string_example1 type is', type(string_example1))
string_example2 = 'Java is better than Python'
print('string_example2 value is =', string_example2, 'and string_example2 type is', type(string_example2))

# 4 BOOLEAN
bool_example1 = True
print('bool_example1 value is =', bool_example1, 'and bool_example1 type is', type(bool_example1))
bool_example2 = False
print('bool_example2 value is =', bool_example2, 'and bool_example2 type is', type(bool_example2))

# 5 LIST
list_example1 = [1, 2, 3, 4, 5]
print('list_example1 value is =', list_example1, 'and list_example1 type is', type(list_example1))
list_example2 = ['apple', 'banana', 'cherry']
print('list_example2 value is =', list_example2, 'and list_example2 type is', type(list_example2))

# 6 DICTIONARY
dict_example1 = {'name': 'Ram', 'age': 30}
print('dict_example1 value is =', dict_example1, 'and dict_example1 type is', type(dict_example1))
dict_example2 = {'city': 'Nagpur', 'country': 'India'}
print('dict_example2 value is =', dict_example2, 'and dict_example2 type is', type(dict_example2))

# 7 TUPLE
tuple_example1 = (10, 20, 30)
print('tuple_example1 value is =', tuple_example1, 'and tuple_example1 type is', type(tuple_example1))
tuple_example2 = ('y', 'z', 'x')
print('tuple_example2 value is =', tuple_example2, 'and tuple_example2 type is', type(tuple_example2))

# 8 SET
set_example1 = {1, 2, 3, 4}
print('set_example1 value is =', set_example1, 'and set_example1 type is', type(set_example1))
set_example2 = {'a', 'b', 'c'}
print('set_example2 value is =', set_example2, 'and set_example2 type is', type(set_example2))

# 9 NONE TYPE
none_example1 = None
print('none_example1 value is =', none_example1, 'and none_example1 type is', type(none_example1))
none_example2 = None
print('none_example2 value is =', none_example2, 'and none_example2 type is', type(none_example2))

# 10 COMPLEX NUMBER
complex_example1 = 2 + 3j
print('complex_example1 value is =', complex_example1, 'and complex_example1 type is', type(complex_example1))
complex_example2 = -1 + 0.5j
print('complex_example2 value is =', complex_example2, 'and complex_example2 type is', type(complex_example2))

# 11 RANGE
range_example1 = range(10)
print('range_example1 value is =', list(range_example1), 'and range_example1 type is', type(range_example1))
range_example2 = range(1, 30, 2)
print('range_example2 value is =', list(range_example2), 'and range_example2 type is', type(range_example2))

# 12 BYTES
bytes_example1 = b'Hello'
print('bytes_example1 value is =', bytes_example1, 'and bytes_example1 type is', type(bytes_example1))
bytes_example2 = bytes([10, 11, 12, 13])
print('bytes_example2 value is =', bytes_example2, 'and bytes_example2 type is', type(bytes_example2))

# 13 BYTEARRAY
bytearray_example1 = bytearray(b'Python')
print('bytearray_example1 value is =', bytearray_example1, 'and bytearray_example1 type is', type(bytearray_example1))
bytearray_example2 = bytearray([65, 66, 67])
print('bytearray_example2 value is =', bytearray_example2, 'and bytearray_example2 type is', type(bytearray_example2))

# 14 FROZENSET
frozenset_example1 = frozenset([1, 2, 3])
print('frozenset_example1 value is =', frozenset_example1, 'and frozenset_example1 type is', type(frozenset_example1))
frozenset_example2 = frozenset(['x', 'y', 'z'])
print('frozenset_example2 value is =', frozenset_example2, 'and frozenset_example2 type is', type(frozenset_example2))

# 15 Function
def function_example1():
    return "This is a function"
print('function_example1 value is =', function_example1(), 'and function_example1 type is', type(function_example1))
def function_example2(x):
    return x * x
print('function_example2 value is =', function_example2(5), 'and function_example2 type is', type(function_example2))

# 16 Method
class MyClass:
    def method_example1(self):
        return "This is a method"
my_object = MyClass()
print('method_example1 value is =', my_object.method_example1(), 'and method_example1 type is', type(my_object.method_example1))
def method_example2(self, y):
    return y + y
MyClass.method_example2 = method_example2
print('method_example2 value is =', my_object.method_example2(10), 'and method_example2 type is', type(my_object.method_example2))

# 17 Class
class ClassExample1:
    pass
print('ClassExample1 value is =', ClassExample1, 'and ClassExample1 type is', type(ClassExample1))
class ClassExample2:
    def __init__(self, value):
        self.value = value
print('ClassExample2 value is =', ClassExample2, 'and ClassExample2 type is', type(ClassExample2))

# 18 Module
import math
print('math module value is =', math, 'and math module type is', type(math))
import datetime
print('datetime module value is =', datetime, 'and datetime module type is', type(datetime))

# 19 Type
type_example1 = type(100)
print('type_example1 value is =', type_example1, 'and type_example1 type is', type(type_example1))
type_example2 = type("Sample String")
print('type_example2 value is =', type_example2, 'and type_example2 type is', type(type_example2))

# 20 Memory View
memoryview_example1 = memoryview(b'Suresh')
print('memoryview_example1 value is =', memoryview_example1, 'and memoryview_example1 type is', type(memoryview_example1))
memoryview_example2 = memoryview(bytearray(b'Nagpur'))
print('memoryview_example2 value is =', memoryview_example2, 'and memoryview_example2 type is', type(memoryview_example2))

# Generator
def generator_example1():
    for i in range(3):
        yield i
gen1 = generator_example1()
print('generator_example1 value is =', list(gen1), 'and generator_example1 type is', type(gen1))
def generator_example2():
    for char in "Hi":
        yield char
gen2 = generator_example2()
print('generator_example2 value is =', list(gen2), 'and generator_example2 type is', type(gen2))

# 22 Ellipse
ellipse_example1 = ...
print('ellipse_example1 value is =', ellipse_example1, 'and ellipse_example1 type is', type(ellipse_example1))
ellipse_example2 = ...
print('ellipse_example2 value is =', ellipse_example2, 'and ellipse_example2 type is', type(ellipse_example2))  

# 23 NotImplemented
notimplemented_example1 = NotImplemented   
print('notimplemented_example1 value is =', notimplemented_example1, 'and notimplemented_example1 type is', type(notimplemented_example1))
notimplemented_example2 = NotImplemented
print('notimplemented_example2 value is =', notimplemented_example2, 'and notimplemented_example2 type is', type(notimplemented_example2))