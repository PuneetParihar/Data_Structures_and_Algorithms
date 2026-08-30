arr=[5,4,6,7,8,2,9]

max=arr[0]
second_max=arr[0]

for element in arr[1:]:
    if element>max and element>second_max:
        second_max=max
        max=element
    elif element>second_max or second_max == max:
        second_max=element
print(second_max)

