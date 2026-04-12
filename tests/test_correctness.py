'''
Correctness evaluate whether the LLM response is factually/Logically correct or not by comparing with the expected output(Not the keyword validation but the semantic validation)

New delhi is the capital of India
The capital of India is New Delhi

// 1. Factual - 
// 2. Logical -  2+2 = 4
// 3. Semantic similarity

User Query -> Expected Answer (Ground Thruth) -> LLM output -> Evaluator LLM compares the value -> score(0-1) - > Compares the Threshold and score

Q:
How to block ATM card?

Expected Answer (Groud Thruth) :
Block ATM card using mobile app or call customer support

Actual Answer:
Call bank customer care to block the ATM card

0.8

Note: GEval helps us in making a customised metrics

'''

from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import GEval
from deepeval.evaluate import evaluate
from tests.banking_chatbot import chatbot



def test_correctness():
    query = "How to apply for a personal loan?"
    output = chatbot(query)
    
    test_Case = LLMTestCase(
        input=query,
        actual_output=output,
        expected_output="You can apply for personal loan by visiting bank or applying through mobile banking or applying through bank website"
    )
    # evaluation_params: List[LLMTestCaseParams] - TO evaluate the metrics depending on the test case parameter
    
    correctness_metrics = GEval(
        name="Quality check",
        evaluation_params = [LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT, LLMTestCaseParams.EXPECTED_OUTPUT],
        evaluation_steps = [
            "Check if the answer explains related to personal loan",
            "Check factual correctness",
            "Check the answer should be relevant to bank",
            "Check banking accuracy"
        ],
        threshold=0.7
    )
    
    evaluate([test_Case], [correctness_metrics])
    
    
