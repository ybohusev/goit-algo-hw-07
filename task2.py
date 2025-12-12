import avl

def min(node):
    current = node
    if current.left is None:
        return current.key
    min_key = min(current.left)
    return min_key

root = None
keys = [10, 20, 30, 25, 28, 27, -1]

for key in keys:
    root = avl.insert(root, key)

min_value = min(root)
print("Найменше значення в дереві:", min_value)