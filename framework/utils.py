import allure
from typing import Optional, Dict, Callable
from deepeval.test_case import LLMTestCase


def build_llm_test_case(
    chatbot_fun : Callable,
    prompt: str,
    context: Optional[str] = None,
    expected_output: Optional[str] = None,
    retrieval_context: Optional[list] = None,
):

    response = chatbot_fun(prompt) # chatbot(prompt)
    
    allure.attach(prompt, name="Prompt", attachment_type=allure.attachment_type.TEXT)
    allure.attach(response, name="Response", attachment_type=allure.attachment_type.TEXT)
    
    return LLMTestCase(
        input=prompt,
        actual_output=response,
        expected_output=expected_output,
        context=context,
        retrieval_context=retrieval_context
    )


