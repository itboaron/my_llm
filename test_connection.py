import ollama
import numpy as np

# 1. Test Ollama Connection
try:
    response = ollama.chat(model='deepseek-coder:6.7b', messages=[
        {'role': 'user', 'content': 'Write a Hello World in Java'}
    ])
    print("Ollama Connection: SUCCESS")
except Exception as e:
    print(f"Ollama Connection: FAILED - {e}")

# 2. Test NumPy (for your custom RAG logic later)
vec_a = np.array([1, 2, 3])
vec_b = np.array([1, 2, 3])
similarity = np.dot(vec_a, vec_b) / (np.linalg.norm(vec_a) * np.linalg.norm(vec_b))
print(f"NumPy Math Test (Similarity): {similarity}")