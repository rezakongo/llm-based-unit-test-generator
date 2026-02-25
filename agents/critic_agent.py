from utils import llm_agent_structured_output
from agent_output_sturctures import CriticOutputStructure
from core import settings

class CriticAgent:
    def __init__(self, critic_prompt_file_path: str, llm: str = settings.critic_llm):
        self.critic_prompt_file_path = critic_prompt_file_path
        self.llm = llm

    def critisize(self, function_to_test: str, test_class: str, test_execution_result: str = ""):
        criticism = llm_agent_structured_output(self.critic_prompt_file_path,
                                                llm=self.llm,
                                                output_structure=CriticOutputStructure,
                                                function_to_test=function_to_test,
                                                test_class=test_class,
                                                test_execution_result = test_execution_result)
        
        return criticism