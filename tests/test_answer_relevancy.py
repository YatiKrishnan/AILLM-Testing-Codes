'''

Answer Relevancy - Does the LLM response actually related to the question that have been asked by the user

- It checks whether the model stayed on the topic

Why?

Traditional SW Testing:

1. System  - deterministic output
2. LLM - Probabilistic


Ex:

Prompt - How to reset ATM Pin?
Relevant Output - You can reset your ATM pin through online or by visiting the bank as well

Irrelevant Output: ATM is used for money withdrwal
You can get the ATM by applying online.
You can open the account online through website and get the ATM



AnswerRelevancy() - class available inside deepeval.

STep by step -

1. Convert the user query into vector embedding  - 0.2, 0.34, 056
2. Convert the output into vector embedding - 0.23, 0.45, 0.67
3. Measure semantic similarity - Semantic Similarity means how similar the two sentences are based on their meaning,
NOT based on the exact words.
cosine -
1. How to reset the ATM pin?
2. How can I change my ATM pin? - 0.9


3. How to reset the ATM pin?
4. How to apply for Personal loan? - 0.1

'''


from deepeval.evaluate import assert_test , evaluate
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import AnswerRelevancyMetric, GEval

from tests.banking_chatbot import chatbot


def test_answer_relevancy_validation():

    query = "Who is the president of USA"
    output = chatbot(query)
    #output = "You can open the FD account by visiting bank"

    print("Chatbot Output:", output)

    test_case = LLMTestCase(
        input=query,
        actual_output=output
    )

    metrics = AnswerRelevancyMetric(threshold=0.7)

    metrics.measure(test_case)
    print("Metric Score:", metrics.score)

    #assert_test(test_case, [metrics])
    evaluate([test_case], [metrics])
    
    # rel= GEval(
    #     name= "Relevance",
    #     criteria="gfdgdg",
    #     evaluation_params=[
    #         LLMTestCaseParams.INPUT,
    #         LLMTestCaseParams.ACTUAL_OUTPUT
    #     ]
        
    # )




'''

User Query -> LLM response --> Create an object for LLMTestCase --> AnswerRelevancyMetric

--> Embedding Comparison --> Similarity scores (0-1) --> score will be compared with Threshold

--> PASS/Fail


Query - [0.2, 0.83, -0.87]
Output - [0.3, 0.6, 0.8]

score - 0-1

'''


# https://developers.openai.com/api/docs/quickstart?desktop-os=windows


# python fileName.py -s -v
# pytest fileName.py
# deepeval test run fileName.py


#$5.90 - 40MN

#API-key










