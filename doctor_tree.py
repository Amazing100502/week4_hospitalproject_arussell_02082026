class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None      # first direct report
        self.right = None     # second direct report
        
    tree = DoctorNode()
    tree.root = DoctorNode("Dr. Croft")

    tree.insert("Dr. Croft", "Dr. Russell", "right")
    tree.insert("Dr. Croft", "Dr. Mickeny", "left")
    tree.insert("Dr. Mickeny", "Dr. Ables", "left")
    tree.insert("Dr. Ables", "Dr. Bailey", "left")
                



class DoctorTree:
    def __init__(self, root_name=None):
        self.root = DoctorNode(root_name) if root_name else None

    def set_root(self, name):
        self.root = DoctorNode(name)

    def preorder(self, node):
        if node is None:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node):
        if node is None:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)

    def postorder(self, node):
        if node is None:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]

print(tree.preorder(tree.root)) # ["Dr. Croft", "Dr. Russell", "Dr. Mickeny", "Dr. Ables", "Dr. Bailey"]
print(tree.inorder(tree.root)) #["Dr. Russell", "Dr. Mckiney", "Dr. Ables", "Dr. Bailey", Dr. Croft"]
print(tree.preorder(tree.root)) # ["Dr. Croft","Dr. Mickeny", "Dr. Ables", "Dr. Bailey", "Dr. Russell"]


# Test your DoctorTree and DoctorNode classes here
