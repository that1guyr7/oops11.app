class TreeNode:
    def __init__(self,x):
        self.data = x
        self.leftChild = None
        self.rightChild = None
root = TreeNode("A")
root.leftChild = TreeNode("B")
root.rightChild = TreeNode("C")
root.leftChild.leftChild = TreeNode("D")
root.rightChild.leftChild = TreeNode("E")
root.leftChild.rightChild = TreeNode("F")
root.rightChild.rightChild = TreeNode("G")
root.rightChild.rightChild.leftChild = TreeNode("H")
root.leftChild.leftChild.leftChild = TreeNode("I")
root.leftChild.rightChild.leftChild = TreeNode("J")

def PreOrderTraversal(root):
    print(root.data)
    if root.leftChild != None:
        PreOrderTraversal(root.leftChild)
    if root.rightChild != None:
        PreOrderTraversal(root.rightChild)
#PreOrderTraversal(root)

def InOrderTraversal(root):
    if root.leftChild != None:
       InOrderTraversal(root.leftChild)
    print(root.data)
    if root.rightChild != None:
        InOrderTraversal(root.rightChild)
#InOrderTraversal(root)

def PostOrderTraversal(root):
    if root.leftChild != None:
        PostOrderTraversal(root.leftChild)
    if root.rightChild != None:
        PostOrderTraversal(root.rightChild)
    print(root.data)
PostOrderTraversal(root)