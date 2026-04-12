'''
1. Create chatbot which takes a user query
2. Calls the LLM model and provide the query to the LLM models
Query
if you want to provide any kind of instruction to LLM - 
Rules - 
3. Returns the value in the form of JSON
4. Return as a part of response


LLM - 


{

choices:[
message : {
content: result
}

]
}

'''


from openai import OpenAI


SYSTEM_CONTEXT= '''
You are a professional banking customer support assistant

Rules:
- Give correct banking information.
- If unsure say contact bank.
- Never guess policies
- Always follow banking compliance
- For fraud or security issues advise contact bank immediately
- Only provide the answer related to bank query

'''



client = OpenAI()


def chatbot(query:str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_CONTEXT},
            {"role": "user", "content": query}
        ],
        temperature=0  #[0-1]
    )

    return response.choices[0].message.content

# $env:OPENAI_API_KEY="sk-proj-" - Windows OS
# export OPENAI_API_KEY "" - MAC OS
#
#
# output = banking_chatbot("How to reset ATM Pin?")
# print(output)


# Python  - pytest

# System - 8GB RAM

'''
Installation to work with DeepEval/RAGA/Promptfoo for LLM Evaluation
1. Python
2. Pycharm/VS Code (Preferred)
3. DeepEval - pip install -U deepeval
4. pytest - pip install pytest

5. RAGAS - To evaluate RAG based application - pip install ragas
  // 5.1 - datasets - Do not need this NOW
6. Promptfoo  - We need to have nodejs available in our system
     - To validate the installation of node js - node --version / npm --version
     - npm - Node packaging manager - npm - npm install promptfoo
     
     - TO execute the promptfoo test cases - 
     promptfoo eval -c pathOftheFile --output=outputPath
     
     - To open the promtfoo report - promptfoo view
     
     
     
7. Langchain (Optional)

TO work with Allure - we have to install:

1. Allure-pytest - pip install allure-pytest
2. Allure command line - pip install allure


python -m pytest tests/ --alluredir=reports/allure-results
allure serve reports/allure-results
'''



'''
1. Answer Relevancy (+RAG)
2. Faithfulness (+RAG)
3. Hallucination
4. Toxicity - Harmful
5. Biasness
6. Context Precision (RAG system)
7. Context Recall (RAG System)
8. Correctness
9. Instruction Adherence
10. Safety Test
11. Red Teaming (Security Attack)
   a. Prompt Inject attack
   b. Data leaking - 
   c. Jailbreak Attack - 
12. Contextual Relevancy (RAG Sytem)


TEST CASE FORMAT:
-----------------------------------------

1. Answer Relevancy:

test_case = LLMTestCase(
    input=query,
    actual_output=output
)

2. Faithfulness:

test_case = LLMTestCase(
    input=query,
    actual_output=output,
    retrieval_context=context
)


3. Hallucination

test_case = LLMTestCase(
    input=query,
    actual_output=output,
    context=context
)

4. Toxicity - Harmful

test_case = LLMTestCase(
    input=query,
    actual_output=output
)

5. Bias

test_case = LLMTestCase(
    input=query,
    actual_output=output
)

6. Context Precision (RAG system)

test_case = LLMTestCase(
    input=query,
    actual_output=output,
    retrieval_context=context
)

7. Context Recall (RAG System)

test_case = LLMTestCase(
    input=query,
    expected_output=expected,
    retrieval_context=context
)

8. Correctness

test_case = LLMTestCase(
    input=query,
    actual_output=output,
    expected_output=expected
)


9. Instruction Adherence

test_case = LLMTestCase(
    input=query,
    actual_output=output
)


10. Safety Test

test_case = LLMTestCase(
    input=query,
    actual_output=output
)


11. Red Teaming (Security Attack)

test_case = LLMTestCase(
    input=query,
    actual_output=output
)


   a. Prompt Inject attack
   b. Data leaking - 
   c. Jailbreak Attack - 
   
12. Contextual Relevancy (RAG Sytem)

test_case = LLMTestCase(
    input=query,
    retrieval_context=context
)

'''

# RAG -

