#A) List Slicing Puzzle

#A.1 Extract every 3rd element starting from the beggining of the list.
data=[2,4,6,8,10,12,14,16,18]
everythird=[]
for i in range(0, len(data), 3):
    everythird.append(data[i])
print(everythird)
 
#A.2 Reverse all the elements in data list, show them.
data=[2,4,6,8,10,12,14,16,18]
data.reverse()
print(data)
 
#A.3 Find the sum of the first 4 and last 4 elements using no slicing(no loops)
data=[2,4,6,8,10,12,14,16,18]
firstfour=data[:4]
lastfour=data[-4:]
total=sum(data[:4])+sum(data[-4:])
print(total)
 
#A.4 Based on data create a 3x3 matrix(nested list).
data=[2,4,6,8,10,12,14,16,18]
matrix=[]
for i in range(0, len(data), 3):
    row=data[i:i+3]
    matrix.append(row)
print(matrix)
 
#A.4.a Use a loop to print the sum of each row based on data.
for row in matrix:
    print(sum(row))
 
#A.4.b (Extended) how to extract the main diagonal using list comprehension and slicing
diagonal=[matrix[i][i] for i in range (len(matrix))]
print(diagonal)
 
#B Write a function that seperates even and odd numbers from 0 to n
def even_odd_lists(n):
    even=[]
    odd=[]
    for i in range(n+1):
        if i%2==0:
            even.append(i)
        else:
            odd.append(i)
    return even,odd
print(even_odd_lists(10))
 
#C Convert a list of coordinates Converts into an immutable tuple of tuples.
coords=[[1,2],[3,4],[5,6]]
def list_to_tuple(coords):
    return tuple(tuple(i) for i in coords)
print(list_to_tuple(coords))
 
 
