
class Node:
    def __init__(self, count):
        self.count = count
        self.keys = set()
        self.prev = None
        self.next = None


class AllOne:

    def __init__(self):
        self.head = Node(0)
        self.tail = Node(0)

        self.head.next = self.tail
        self.tail.prev = self.head

        self.key_map = {}

    def insert_after(self, prev_node, new_node):
        next_node = prev_node.next

        prev_node.next = new_node
        new_node.prev = prev_node

        new_node.next = next_node
        next_node.prev = new_node

    def remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def inc(self, key):

        if key not in self.key_map:

            if self.head.next.count != 1:
                new_node = Node(1)
                self.insert_after(self.head, new_node)
            else:
                new_node = self.head.next

            new_node.keys.add(key)
            self.key_map[key] = new_node

        else:
            curr = self.key_map[key]
            next_count = curr.count + 1

            # Check whether next bucket exists
            if curr.next.count != next_count:
                new_node = Node(next_count)
                self.insert_after(curr, new_node)
            else:
                new_node = curr.next

            new_node.keys.add(key)
            self.key_map[key] = new_node

            curr.keys.remove(key)

            # Remove empty bucket
            if not curr.keys:
                self.remove_node(curr)

    def dec(self, key):

        curr = self.key_map[key]
        prev_count = curr.count - 1

        curr.keys.remove(key)

        if prev_count == 0:
            del self.key_map[key]

        else:
            # Check whether previous bucket exists
            if curr.prev.count != prev_count:
                new_node = Node(prev_count)
                self.insert_after(curr.prev, new_node)
            else:
                new_node = curr.prev

            new_node.keys.add(key)
            self.key_map[key] = new_node

        # Remove empty bucket
        if not curr.keys:
            self.remove_node(curr)

    def getMaxKey(self):
        if self.tail.prev == self.head:
            return ""

        return next(iter(self.tail.prev.keys))

    def getMinKey(self):
        if self.head.next == self.tail:
            return ""

        return next(iter(self.head.next.keys))