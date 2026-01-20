# Program to calculate the height of a Binary Tree

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Function to calculate height
def height(root):
    if root is None:
        return 0

    left_height = height(root.left)
    right_height = height(root.right)

    return max(left_height, right_height) + 1


# Creating the Binary Tree
root = Node(23)
root.left = Node(5)
root.right = Node(18)

root.left.left = Node(70)
root.left.right = Node(10)
root.left.right.left = Node(8)

root.right.left = Node(15)
root.right.left.right = Node(12)


# Display Height
print("Height of the tree is:", height(root))