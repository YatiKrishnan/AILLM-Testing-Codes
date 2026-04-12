import allure
from app.banking_chatbot import chatbot
from ragas import evaluate
#from ragas.metrics import _context_precision, _context_recall
from ragas.metrics.collections import ContextPrecision, ContextRecall, ContextRelevance
from app.retriever import retriever_context
from datasets import Dataset
from ragas.llms import llm_factory
from openai import OpenAI

@allure.feature("RAG Test")
def test_rag_ragas():
    # query
    # output
    # Test case - datasets
    # Evaluator
    client = OpenAI()
    llm = llm_factory("gpt-4o-mini", client=client)
    precision = ContextPrecision(
    llm=llm
)
    query = "How to reset ATM PIN?"
    context = retriever_context(query)
    output = chatbot(query)
    expected_output = "ATM pin can be reset via ATM or internet banking"
    
    test_case = Dataset.from_dict({
        "question":[query],
        "answer":[output],
        "contexts": [context],
        "ground_truth":[expected_output]
    })
    
    ragas_result = evaluate(dataset=test_case, metrics=[precision], llm=llm)
    print(ragas_result)
    
    allure.attach(str(ragas_result), name= "RAG Test Result")
    
    assert ragas_result["context_precision"][0] > 0.6, "Failed due to very low score"