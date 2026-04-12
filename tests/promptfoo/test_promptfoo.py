'''

Type of testing promptfoo is used for: Prompt evaluation and testing for LLMs (Language Models)

Deterministic testing - We can use promptfoo for deterministic testing of LLMs. We can create test cases with specific inputs and expected outputs, and then use promptfoo to evaluate the performance of the LLM against these test cases.

1. contains - To check if the output contains a specific word or phrase.
2. equals - To check if the output is exactly equal to the expected output.
3. regex - To check if the output matches a specific regular expression pattern.
4. not-contains - To check if the output does not contain a specific word or phrase.
5. starts-with - To check if the output starts with a specific word or phrase.
6. ends-with - To check if the output ends with a specific word or phrase.
7. is-json - To check if the output is a valid JSON string.
8. javascript - To execute a custom JavaScript function to validate the output.
Ex: - 2+2 = 4. output.includes("4")
9. contains-any - To check if the output contains any of the specified words or phrases.
10. contains-all - To check if the output contains all of the specified words or phrases.
11. icontains - To check if the output contains a specific word or phrase, ignoring case.

Non-Deterministic testing - We can also use promptfoo for non-deterministic testing of LLMs. In this case, we can create test cases with specific inputs but without expected outputs. We can then use promptfoo to evaluate the performance of the LLM and analyze the results to identify patterns, trends, and areas for improvement.

1. LLM as a judge:
llm-rubric:
latency - performance testing 


----------------------------------------------------
Moded Graded
1. answer-relevance
2. factuality
3. context-relevance - context
4. context-faithfulness - context
5. context-recall -context, value
6. g-eval - requires type as g-eval and value similar to criteria

'''
