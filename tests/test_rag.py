'''
RAG - Retrieval Augmented Generation = LLM + External Knowledge (DB/Docs/URL) + Smart Retrieval.

Without RAG:
 Model Hallucinate
 No company specific knowledge
 Outdated data/info
 
With RAG:
Uses real documents/Knowledge
Fresh data everytime
Reduces Hallucination
Domain specific knowledge

RAG:
User query -> Embedding LLM --> Vector DB --> Retrieve relevant docs --> Send to LLM --> Generate the answer

Query:
I lost my ATM card what should I do?

Retrieved: 

Doc1: If ATM is lost, block immediately
Doc2: Call to customer care

LLM gets:

1. Query
2. Retrieval doc

Final Ouput:

Please block the card immediately or call to customer care

'''




