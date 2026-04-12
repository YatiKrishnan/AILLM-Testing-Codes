'''
The capital of India is Delhi

Q: What is capital of India?

A: Delhi - Faithful 1

A1: Delhi is the capital of india and the population is 20mn. 0.5



Failthfulness:

1. Answer is coming from the context that you have given to the AI.
2. There should not have to have Hallucincated data.
3. There should not be unsupported claims.


Context: 
You can reset by using Online or by vising the bank.

Answer:
You can rest by using online , visiting bank and calling customer support.



User query -> Retrieve the context -> LLM generates the answer -> Evaluation model check - Whether the answer is supported by the context



'''

# Tool/Library - Jar -> packages -> classes - > methods and properties


from deepeval.metrics import FaithfulnessMetric , HallucinationMetric
from deepeval.test_case import LLMTestCase
from deepeval.evaluate import evaluate
from tests.banking_chatbot import chatbot

def test_faithfulness_metrics():
    
    query = "How to block stolen ATM card?"
    output = chatbot(query)
    
    print(output)
    
    test_case = LLMTestCase(
        input=query,
        actual_output=output,
        retrieval_context=["ATM card can be blocked using mobile app or by calling customer support",
        "ATM card can be blocked via visiting bank"
        ],
        context=["ATM card can be blocked via visiting bank"]
    )
    
    faithful = FaithfulnessMetric(threshold=0.8)
    hal = HallucinationMetric(threshold=0.3) // 0-1 - 1
    
    faithful.measure(test_case)
    hal.measure(test_case)
    print(faithful.score)
    
    evaluate([test_case], [faithful, hal])
    

# Hallucination - RAG - context = ""
# Toxicity -
# Bias -