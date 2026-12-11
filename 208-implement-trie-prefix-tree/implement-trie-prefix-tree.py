class TrieNode:

	def __init__(self):

		self.children = {}
		self.isWord = False

class Trie(object):

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()

            curr = curr.children[ch]
        
        curr.isWord = True

    def search(self, word):
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                return False
            else:
                curr = curr.children[ch]

        return curr.isWord

    def startsWith(self, word):
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                return False
            else:
                curr = curr.children[ch]

        return True


        


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)