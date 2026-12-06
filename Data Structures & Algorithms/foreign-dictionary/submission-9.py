from collections import defaultdict
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        
        graph = defaultdict(set)
        visited = defaultdict(bool)
        topology_stack = []

        for word in words:
            for char in word:
                if char not in visited:
                    visited[char] = False
                    graph[char] = set()

        def build_graph():
            total_chars = 0
            for i in range(len(words) - 1):
                first_word = words[i]
                second_word = words[i+1]

                if len(first_word) > len(second_word) and first_word.startswith(second_word):
                    return False

                for first_word_char, second_word_char in zip(first_word, second_word):
                    if first_word_char == second_word_char:
                        continue
                    else:
                        if first_word_char not in graph:
                            graph[first_word_char] = set(second_word_char)
                        else:
                            graph[first_word_char].add(second_word_char)
                        break

            return True
        
        if not build_graph():
            return ''

        def dfs(char_i):
            visited[char_i] = True

            if char_i in graph:
                for char in graph[char_i]:
                    if not visited[char]:
                        dfs(char)
            
            topology_stack.append(char_i)            

        for char_key in graph.keys():
            if not visited[char_key]:
                dfs(char_key)
        
        if len(topology_stack) == len(visited):
            return ''.join(topology_stack[::-1])
        else:
            return ''

