class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, parent_name, doctor_name, side, current_node=None):
        if self.root is None:
            print("❌ No root doctor exists.")
            return False

        if current_node is None:
            current_node = self.root

        if current_node.name == parent_name:
            if side.lower() == "left":
                if current_node.left is None:
                    current_node.left = DoctorNode(doctor_name)
                    return True
                else:
                    print("❌ Left side already occupied.")
                    return False

            elif side.lower() == "right":
                if current_node.right is None:
                    current_node.right = DoctorNode(doctor_name)
                    return True
                else:
                    print("❌ Right side already occupied.")
                    return False
            else:
                print("❌ Side must be 'left' or 'right'.")
                return False

        found = False
        if current_node.left:
            found = self.insert(parent_name, doctor_name, side, current_node.left)

        if not found and current_node.right:
            found = self.insert(parent_name, doctor_name, side, current_node.right)

        return found

    def preorder(self, node):
        if node is None:
            return []
        return (
            [node.name]
            + self.preorder(node.left)
            + self.preorder(node.right)
        )

    def inorder(self, node):
        if node is None:
            return []
        return (
            self.inorder(node.left)
            + [node.name]
            + self.inorder(node.right)
        )

    def postorder(self, node):
        if node is None:
            return []
        return (
            self.postorder(node.left)
            + self.postorder(node.right)
            + [node.name]
        )


if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")

    tree.insert("Dr. Croft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Croft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print(tree.preorder(tree.root))
    print(tree.inorder(tree.root))
    print(tree.postorder(tree.root))


"""
DESIGN MEMO

A tree structure is appropriate for modeling the doctor reporting system
because hospital management follows a clear hierarchy. Each doctor may
supervise other doctors, making a binary tree a natural way to represent
these parent-child relationships. Trees allow leadership structures to be
visualized and traversed efficiently without relying on flat data structures
like lists or dictionaries.

Traversal methods serve different real-world purposes. Preorder traversal is
useful when generating reports that must process supervisors before their
subordinates. Inorder traversal is helpful when data needs to be processed in
a structured or sorted manner. Postorder traversal is ideal for workflows
where subordinate tasks must be completed before higher-level decisions are
made.

Heaps are well suited for emergency room intake systems because they always
prioritize the most urgent case. A min-heap ensures that the patient with the
lowest urgency score is treated first while maintaining efficient insertion
and removal times. This mirrors real-time systems where priorities constantly
change, such as operating systems and hospital triage systems, making heaps a
powerful and realistic data structure choice.
"""
