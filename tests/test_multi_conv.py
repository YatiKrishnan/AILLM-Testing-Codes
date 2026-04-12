import allure
from ragas import evaluate
from ragas.dataset_schema import EvaluationDataset, MultiTurnSample
from ragas.messages import HumanMessage, AIMessage
from ragas.metrics import AspectCritic, DiscreteMetric
from app.banking_history_chatbot import chatbot
from app.retriever import retriever_context_multi

def test_multi_turn_conversation():
    # Q -> A -> Q -> A -> Q -> A
    
    # query
    # output
    # Test Case
    # Evaluator
    
    conversation = [
        "How to reset ATM PIN?",
        "Can I do it online?",
        "Do I need registered mobile number?",
        "Is there any fees for pin reset?",
        "What to do If I lost card?"
    ]
    
    history = []
    messages = []
    
   
    
    for i, query in enumerate(conversation, start=1):
        # output
        # retrieval_context
        response = chatbot(query, history=history)
        retrieved_context = retriever_context_multi(query)
        
        history.append((query, response))
        
        allure.attach(query, name=f"Query Turn {i}", attachment_type=allure.attachment_type.TEXT)
        
        allure.attach(response, name=f"Response Turn {i}", attachment_type=allure.attachment_type.TEXT)
        
        # allure.attach(retrieved_context, name=f"Retrieved Context {i}", attachment_type=allure.attachment_type.TEXT)
        
        hm = HumanMessage(content=query)
        am = AIMessage(content=response)
        messages.append(hm)
        messages.append(am)
       # i = i+1
        
        
    # Test Case Preparation
    datasets = EvaluationDataset(
        samples=[
            MultiTurnSample(user_input=messages)
        ]
    )
    
    metrics = [
        AspectCritic(
            name = "Coherence",
            definition = "Evaluate the coherence of the multi-turn conversation. Coherence refers to how well the responses in the conversation logically follow from the previous messages and maintain a consistent topic.",
        ),
        AspectCritic(
            name = "helpfulness",
            definition = "Evaluate the helpfulness of the multi-turn conversation. Helpfulness refers to how well the responses in the conversation provide useful and actionable information to the user.",
        ),
        AspectCritic(
            name = "context_retention",
            definition = "Evaluate the context retention of the multi-turn conversation. Context retention refers to how well the responses in the conversation retain and utilize the context from previous messages to provide relevant and accurate information."
        )  
    ]
    
    '''
    1. coherence
    2. helpfulness
    3. correctness
    4. context_retention
    5. safety
    6. Contextual relevancy
    
    '''
 
    result = evaluate(datasets, metrics)
    
    allure.attach(str(result), name="Evaluation Result", attachment_type=allure.attachment_type.TEXT)
    
    fullconverations = ""
    for q,a in history:
        fullconverations = fullconverations + "Query: " + q + "\n" + "Answer: " + a + "\n"
    
    allure.attach(fullconverations, name="Full Conversation", attachment_type=allure.attachment_type.TEXT) 

    scores = result.scores[0]
    
    assert float(scores.get("Coherence")) >=0.7
    assert float(scores.get("helpfulness")) >=0.7
    assert float(scores.get("context_retention")) >=0.7

    
        
        
        