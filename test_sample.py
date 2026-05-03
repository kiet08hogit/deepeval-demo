from dotenv import load_dotenv
load_dotenv()

from deepeval import assert_test
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import GEval
from deepeval.models import GeminiModel

def test_correctness():
    gemini_model = GeminiModel(model="gemini-2.5-pro")
    
    correctness_metric = GEval(
        name="Correctness",
        criteria="Determine if the 'actual output' is correct based on the 'expected output'.",
        evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT, LLMTestCaseParams.EXPECTED_OUTPUT],
        threshold=0.5,
        model=gemini_model
    )
    test_case = LLMTestCase(
        input="What if the shoes don't fit?",
        actual_output="You can exchange them for a different size or get a full refund within 30 days.",
        expected_output="You can get a full refund within 30 days."
    )
    assert_test(test_case, [correctness_metric])