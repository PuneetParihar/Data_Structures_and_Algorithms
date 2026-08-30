a = "((())()()())"

left = []
right = []
left_num=0
left_depth=0
right_num=0
right_depth=0

for i in a:
    if i=="(":
        left.append((left_num,left_depth))
        left_num+=1
        left_depth+=1
    if i==")":
        right.append((right_num,left_depth-1))
        right_num+=1
        left_depth-=1

print(left)
print(right)
left = [i for i in left if i[1]!=0]
right = [i for i in left if i[1]!=0]
print(left)
print(right)

left_pos=0
right_pos=0
left_f=True
right_f=True
out=''
for i in range(2*len(left)):
    print(i)
    print(left_pos)
    print(right_pos)
    if i==0:
        out+='('
        left_pos+=1
    elif left_f :
        out+='('
        left_pos+=1
        print('b')
    elif right_f :
        out+=')'
        right_pos+=1
        print('c')
    if left_pos>=len(left):
        left_f=False
        right_f=True
        print('left')
    elif left_f and left[left_pos][1]>left[left_pos-1][1]:
        left_f=True
        right_f=False
        print('left')
    elif left_f and  left[left_pos][1]<=left[left_pos-1][1]:
        left_f=False
        right_f=True
        print('right')
    elif right_f and right[right_pos][1]<right[right_pos-1][1] :
        left_f=False
        right_f=True
        print('right')
    elif right_f and right[right_pos][1]>=right[right_pos-1][1] :
        left_f=True
        right_f=False
        print('left')
    print(out)
    print('#####')
print(out)