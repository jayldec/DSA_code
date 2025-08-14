import collections

class TrieNode:
    def __init__(self):
        self.children = collections.defaultdict(TrieNode)
        self.isWord = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for w in word:
            node = node.children[w]
        node.isWord = True

    def search(self, word):
        node = self.root
        osf = ''
        for c in word:
            if c not in node.children: break
            node = node.children[c]
            osf += c
            if node.isWord: return osf
        return word

class Solution:
    def replaceWords(self, dict: list[str], sentence: str) -> str:
        trie = Trie()
        for word in dict:
            trie.insert(word)
        return ' '.join(trie.search(word) for word in sentence.split())

if __name__=="__main__":
    dictionary =["a","b","c"]
    sentence ="aadsfasf absbs bbab cadsfafs"
    s=Solution()
    res=s.replaceWords(dictionary,sentence)
    print(res)










