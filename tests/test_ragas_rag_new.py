import allure

from ragas import evaluate
from ragas.dataset_schema import EvaluationDataset, SingleTurnSample
from ragas.metrics import ContextPrecision

from app.banking_chatbot import chatbot
from app.retriever import retriever_context

@allure.feature("RAG Test")
@allure.story("Context Precision Evaluation")
def test_rag_context_precision():


    query = "How to reset ATM PIN?"


    retrieved_contexts = retriever_context(query)   
    response = chatbot(query)

    expected_answer = "ATM PIN can be reset via ATM or internet banking"

  
    dataset = EvaluationDataset(
        samples=[
            SingleTurnSample(
                user_input=query,
                response=response,
                retrieved_contexts=retrieved_contexts,
                reference=expected_answer
            )
        ]
    )

 
    result = evaluate(
        dataset,
        metrics=[ContextPrecision()]
    )

    print("\n===== RAGAS RESULT =====")
    print(result)

  
    score = result.scores[0]["context_precision"]

    allure.attach(
        str(result),
        name="RAGAS Context Precision Result"
    )

    assert score > 0.6, f"Context precision too low: {score}"