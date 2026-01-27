# print set
data = {1,2,2,4,5}
print(data)

# convert list into set
list_data = [10,10,30,30,30,40]

set_data = set(list_data)
print(set_data)

# add()
# only add single element
data.add(99)
print(data)

# update()
# add more than one element
x_data = {7,7,8,9}

data.update(x_data)
print(data)

# remove()
# can only remove one element
data.remove(8)
print(data)

# discard()
# can only discard one element
data.discard(9)
print(data)

# pop()
# remove a random element
removed_element = data.pop()
print(removed_element)
print(data)

# clear()
# clear whole list
data.clear()
print(data)

# Set Union
A = {1,2,3}
B = {2,3,4,5}

result = A | B
print(result)

# Set Intersection
A = {1,2,3}
B = {2,3,4,5}

result = A & B
print(result)

# Set Difference
A = {1,2,3}
B = {2,3,4,5}

result = A - B
print(result)

result = B - A
print(result)

# Set Symmetric Difference
A = {0,1,2,3}
B = {2,3,4,5,9}

result = A ^ B
print(result)