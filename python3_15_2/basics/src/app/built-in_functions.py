
str_integer = "42"
print(str_integer + ' is a ' + str(type(str_integer)))
integer_number = int(str_integer)
print(str(integer_number) + ' is a ' + str(type(integer_number)))

str_float = "3.14"
print(str_float + ' is a ' + str(type(str_float)))
float_number = float(str_float)
print(str(float_number) + ' is a ' + str(type(float_number)))

string_boolean = str(False)
print(string_boolean + ' is a ' + str(type(string_boolean)))
boolean_value = bool(string_boolean)
print(str(boolean_value) + ' is a ' + str(type(boolean_value)))
