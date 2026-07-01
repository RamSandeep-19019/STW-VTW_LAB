class node:
    def __init__(self,value):
        self.value=value
        self.left=None
        self.right=None

def insert_node(root,x):
    new_node=node(x)

    if root==None:
        root=new_node
        return root
    # else:
    #     temp=root
    #     while temp.next==None:
    #         temp=temp.next
    #     temp.next=new_node

    if x > root.value:
        root.right=insert_node(root.right,x)
    elif x < root.value:
        root.left=insert_node(root.left,x)
    
    return root

def inorder_repr(root):
    if root == None:
        return
    
    inorder_repr(root.left)
    print(root.value, end=" ")
    inorder_repr(root.right)

def create_BST(arr):
    root=None
    for x in arr:
        root=insert_node(root,x)
    return root

def findMin(root):
    if root==None:
        return
    if root.left!=None:
        findMin(root.left)
    else:
        print(root.value)
        return

def findMax(root):
    if root==None:
        return
    if root.right!=None:
        findMax(root.right)
    else:
        print(root.value)
        return

def findmax2(root):
    if root==None:
        return None
    if root.right!=None:
        findmax2(root.right)
    else:
        return root.value
        

def findValue(root,x):
    if root==None:
        return root
    elif root.value==x:
        return root
    else:
         if x > root.value:
            root.right=findValue(root.right,x)
         elif x < root.value:
            root.left=findValue(root.left,x)
    return root    
def findSuccessor(root,x):
        temp2=findValue(root,x)
        
        findMin(temp2.right)
        
def findPredecessor(root,x):
        temp3=findValue(root,x)
        findMax(temp3.left)

def casee3(root):
    t=findMax(root.left)
    root.left=deletion(root.left,t)
    root.value=t
    return root
        
def deletion(root,x):

    if root==None:
        return root
    elif x==root.value:
        if root.left==None and root.right==None:
            return None
        elif root.left!=None and root.right==None:
            return root.left
        elif root.left==None and root.right!=None:
            return root.right
        elif root.left!=None and root.right!=None:
            root=casee3(root)
    else:
        if x > root.value:
            root.right= deletion(root.right,x)
        elif x < root.value:
            root.left= deletion(root.left,x)
    return root
 

arr=[int(x) for x in input().split()]
root=create_BST(arr)
print("Inorder representation: ",end=":")
inorder_repr(root)
print("\n maximum:",end=":")
findMax(root)
print("\n minimum:",end=":")
findMin(root)
print("Enter the value of the input node",end=":")
x=int(input())
print(findValue(root,x).value)
print("the smallest element greater than the input node in the tree",end=":")
findSuccessor(root,x)
print("\n")
print("the largest element smaller than the input node in the tree",end=":")
findPredecessor(root,x)
print("Enter the value to print: " ,end="")
x=int(input())
root=deletion(root,x)
inorder_repr(root)
# 50 40 30 35 48 45 49 60 65
