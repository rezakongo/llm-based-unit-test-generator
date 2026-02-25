from utils import llm_agent_structured_output
from agent_output_sturctures import JudgeOutputStructure
from core import settings

class JudgeAgent:
    def __init__(self, critic_prompt_file_path: str):
        self.critic_prompt_file_path = critic_prompt_file_path

    def judge(self, function_to_test: str, test_class: str, tic_grade: float, tic_criticism: str, bcfr_grade: float, bcfr_criticism: str, ipr_grade: float, ipr_criticism: str, exception_rate:float):
        judgement = llm_agent_structured_output(self.critic_prompt_file_path,
                                                llm=settings.judje_llm,
                                                output_structure=JudgeOutputStructure,
                                                function_to_test=function_to_test,
                                                test_class=test_class,
                                                tic_grade=tic_grade,
                                                tic_criticism=tic_criticism,
                                                bcfr_grade=bcfr_grade,
                                                bcfr_criticism=bcfr_criticism,
                                                ipr_grade=ipr_grade,
                                                ipr_criticism=ipr_criticism,
                                                exception_rate=exception_rate
                                                )
        
        return judgement