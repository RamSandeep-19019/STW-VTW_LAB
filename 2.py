str=input()
arr1=[]
for  i in range(len(str)):
    if str[i]=='[' or str[i]==']' or str[i]=='(' or str[i]==')' or str[i]==',' or str[i]==" ":
        continue
    else:
        arr1.append(int(str[i]))
    
maxi=-999999
for i in arr1:
    maxi=max(maxi,i)

n=maxi+1
# print(arr1)
arr=[[0]*n for i in range(n) ]
# print(maxi)
for i in range(0,len(arr1),2):
    
        arr[arr1[i]][arr1[i+1]]=1
        arr[arr1[i+1]][arr1[i]]=1

list1={}

for i in range(n):
    temp=[]
    for j in range(n):
        if arr[i][j]==1:
            temp.append(j)
    list1.update({i:temp})


print("List representation: \n",list1)
print("Matrix representation: \n",arr)
#-------BFS--------
print("BFS")
stk=[0]
visited=[0]*n
# visited[0]=1
while stk!=[]:
    u=stk[0]
    stk.remove(u)
    if(visited[u]==1):
        continue
    print(u,end=" ")
    visited[u]=1
    for i in range(n):
        if arr[u][i]==1 and visited[i]!=1:
            stk.append(i)

#------DFS-------
print("\nDFS")
stk.clear()
stk=[0]
visited.clear()
visited=[0]*n

while stk!=[]:
    u=stk[-1]
    stk.remove(u)
    # if(visited[u]==1):
    #     continue
    print(u,end=" ")
    visited[u]=1
    for i in range(n):
        if arr[u][i]==1 and visited[i]!=1:
            stk.append(i)
            visited[i]=1
 