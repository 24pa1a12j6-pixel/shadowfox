def format_value(number, specifier):
    result = format(number, specifier)
    return result
output = format_value(145, 'o')
print(output)
