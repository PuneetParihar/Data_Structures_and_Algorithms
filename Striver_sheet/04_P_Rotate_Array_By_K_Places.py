arr = [5,4,6,3,2,1]
k=2
rotate='left'

def reverse(arr):
     l=len(arr)
     arr2=[arr[l-k] for k in range(1,l+1)]
     return arr2

def rotate_array_opt(k,rotate):

     if rotate=='right':
          k=len(arr)-k
          
     sub_arr_1=arr[0:k]
     sub_arr_2=arr[k:]

     if rotate=='left':
          return sub_arr_2 + reverse(sub_arr_1)
     else:
          return sub_arr_2 + sub_arr_1

print(rotate_array_opt(k,'left'))
print('######')
print(rotate_array_opt(k,'right'))