import avl

def sum(node):
    if node is None:
        return 0
    return node.key + sum(node.left) + sum(node.right)

root = None
keys = [10, 20, 30, 25, 28, 27, -1]

for key in keys:
    root = avl.insert(root, key)

sum_value = sum(root)
print("Сума:", sum_value)