# TRIE Approach
word_list = ["flower", "flour", "flow","flowerence"]

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word):
        node = self.root
        for char in word:
            if char in node.children:
                node = node.children[char]
            else:
                return False
        return node.is_end_of_word


word_list_trin_node = Trie()
for word in word_list:
    word_list_trin_node.insert(word)

common_prefix = ''
node = word_list_trin_node.root
while len(list(node.children.keys())) == 1:
    common_prefix+=list(node.children.keys())[0]
    node = node.children[list(node.children.keys())[0]]

print(common_prefix)
