# first way 

import allure
from ragas import evaluate
from ragas.metrics import (context_precision, context_recall, faithfulness, answer_relevancy)

from app.banking_chatbot import chatbot
from app.retriever import retriever_context

from ragas.dataset_schema import EvaluationDataset, SingleTurnSample
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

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
    
    llm  = ChatOpenAI(model="gpt-4o-mini")
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    
    
    result = evaluate(
        dataset=test_case,
        metrics=[
            context_precision,
            context_recall,
            faithfulness,
            answer_relevancy
        ],
        llm= llm,
        embeddings= embeddings
    )
    
    print(result)
    scores = dict(result.scores[0])
    
    precision = scores['context_precision']
    recall = scores['context_recall']
    faithfulness_score = scores['faithfulness']
    answer_relevancy_score = scores['answer_relevancy']
    
    allure.attach(query, name="Query", attachment_type=allure.attachment_type.TEXT)
    allure.attach(output, name="Response", attachment_type=allure.attachment_type.TEXT)

    allure.attach(str(retriever_contexts), name="Retrieved Contexts", attachment_type=allure.attachment_type.TEXT)
    
    
    
    

