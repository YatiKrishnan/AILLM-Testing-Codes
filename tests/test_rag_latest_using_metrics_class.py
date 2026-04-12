# 2nd way 

import allure
from openai import OpenAI
from ragas import evaluate
from ragas.metrics import (LLMContextPrecisionWithReference, 
LLMContextRecall, 
Faithfulness,
ResponseRelevancy
)

from app.banking_chatbot import chatbot
from app.retriever import retriever_context

from ragas.dataset_schema import EvaluationDataset, SingleTurnSample
from ragas.llms import llm_factory
from ragas.embeddings import OpenAIEmbeddings

@allure.feature("RAG Pipeline Evaluation")
@allure.story("Evaluate the RAG pipeline for banking chatbot")
def test_rag_pipeline():
    
    # query
    # output
    # Test case 
        # query
        # output
        # retireved_contexts
        # reference - expected output (if needed) or groud truth
    # Evaluator
    
    
    query = "How to reset ATM Pin?"
    output = chatbot(query)
    retriever_contexts = retriever_context(query)
    expected_output = "ATM pin can be reset via ATM or Internet banking"
    
    # Dataset - Test case preparation
    test_case = EvaluationDataset(
        samples=[
            SingleTurnSample(
                user_input=query,
                response=output,
                retrieved_contexts=retriever_contexts,
                reference=expected_output
            )
        ]  
    )
    client = OpenAI()
    llm  = llm_factory(model="gpt-4o-mini", client=client)
    embeddings = OpenAIEmbeddings(client=client, model="text-embedding-3-small")
    
    
    metrics = [
        LLMContextPrecisionWithReference(llm=llm),
        LLMContextRecall(llm=llm),
        Faithfulness(llm=llm),
        ResponseRelevancy(llm=llm, embeddings=embeddings)
    ]
    
    
    result = evaluate(
        dataset=test_case,
        metrics=metrics
    )
    
    print(result)
    scores = dict(result.scores[0])
    
    # precision = scores['llm_context_precision_with_reference']
    # recall = scores['context_recall']
    # faithfulness_score = scores['faithfulness']
    # answer_relevancy_score = scores['answer_relevancy']
    
    allure.attach(query, name="Query", attachment_type=allure.attachment_type.TEXT)
    allure.attach(output, name="Response", attachment_type=allure.attachment_type.TEXT)

    allure.attach(str(retriever_contexts), name="Retrieved Contexts", attachment_type=allure.attachment_type.TEXT)
    
    
    
    

