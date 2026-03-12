import re
from collections import defaultdict
import math

class SearchEngine:
    def __init__(self):
        self.documents = {}
        self.inverted_index = defaultdict(set)
        self.doc_count = 0
    
    def add_document(self, doc_id, content):
        self.documents[doc_id] = content
        words = self._tokenize(content)
        for word in set(words):
            self.inverted_index[word].add(doc_id)
        self.doc_count += 1
    
    def _tokenize(self, text):
        return re.findall(r'\w+', text.lower())
    
    def _calculate_tf(self, word, doc_id):
        words = self._tokenize(self.documents[doc_id])
        return words.count(word) / len(words) if words else 0
    
    def _calculate_idf(self, word):
        doc_freq = len(self.inverted_index[word])
        return math.log(self.doc_count / (1 + doc_freq))
    
    def search(self, query, top_k=5):
        query_words = self._tokenize(query)
        scores = defaultdict(float)
        
        for word in query_words:
            if word in self.inverted_index:
                idf = self._calculate_idf(word)
                for doc_id in self.inverted_index[word]:
                    tf = self._calculate_tf(word, doc_id)
                    scores[doc_id] += tf * idf
        
        results = sorted(scores.items(), key=lambda x: -x[1])[:top_k]
        return [(doc_id, self.documents[doc_id], score) for doc_id, score in results]

if __name__ == "__main__":
    engine = SearchEngine()
    engine.add_document(1, "Python is a programming language")
    engine.add_document(2, "Java is also a programming language")
    engine.add_document(3, "Python is great for data science")
    
    results = engine.search("Python programming")
    print("Search results for 'Python programming':")
    for doc_id, content, score in results:
        print(f"Doc {doc_id} (score: {score:.3f}): {content}")
