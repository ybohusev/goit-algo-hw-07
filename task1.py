import avl

def max(node):
    current = node
    if current.right is None:
        return current.key
    max_key = max(current.right)
    return max_key

root = None
keys = [10, 20, 30, 25, 28, 27, -1]

for key in keys:
    root = avl.insert(root, key)

max_value = max(root)
print("Найбільше значення в дереві:", max_value)