'''
Definition: Measures the proportion of retrieved documents that are relevant to the query out of all the documents retrieved.

Example:
Query: "Stolen ATM card."
Retrieved documents: 5 total, of which 3 are relevant and 2 are irrelevant.
Precision = 3/5=0.6 (60%).


2.	Context Recall

Definition: Measures the proportion of relevant documents that are successfully retrieved out of all the relevant documents available in the dataset.
 


Example:
•	Query: " Stolen ATM card"
•	Ground truth (relevant documents): 5 documents.
•	Retrieved documents: 3
•	Recall = 3/5 = 0.6 (60%).



'''
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import ContextualPrecisionMetric, ContextualRecallMetric, ContextualRelevancyMetric, AnswerRelevancyMetric, FaithfulnessMetric
from deepeval.evaluate import evaluate
from app.banking_chatbot import chatbot
from framework.utils import build_llm_test_case
from framework.metrics import get_metric



BANK_CONTEXT = [
    "Unauthorized transaction must be reported to bank"
    "ATM PIN can be reset using ATM or net banking",
    "Stolen card must be blocked immediately by contacting bank."
    "Unauthorized transaction must be reported to bank's customer support"
]

def test_rag_metrics():
    
    prompt = "What should I do when there is unauthorized transaction?"
    
    # output = chatbot(prompt)
    
    # test_cases = LLMTestCase(
    #     input=prompt,
    #     actual_output=output,
    #     retrieval_context=BANK_CONTEXT,
    #     expected_output="You must report to the bank"
    # )
    
    # precision = ContextualPrecisionMetric(threshold=0.5, verbose_mode=True)
    # recall = ContextualRecallMetric(threshold=0.6, verbose_mode=True)
    # relevancy = ContextualRelevancyMetric(threshold=0.7, verbose_mode=True)
    # faith = FaithfulnessMetric(threshold=0.7, verbose_mode=True)
    # ansrel = AnswerRelevancyMetric(threshold=0.7)
    
    
    test_case = build_llm_test_case(chatbot, prompt, retrieval_context=BANK_CONTEXT, expected_output="You must report to the bank")

    precision = get_metric("contextual_recall")
    result = evaluate([test_case], [precision])
    print(result)
    
