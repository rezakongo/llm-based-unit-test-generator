from langgraph.graph import StateGraph, START, END
from agent_output_sturctures import JudgeOutputStructure
from core import settings
from states import UnitTestGeneratorState
from agents import CriticAgent
from utils import count_test_statements, llm_agent_structured_output


class CriticJudge:
    def __init__(self):
        self.create_graph()

    @property
    def get_graph(self):
        return self.graph

    def criticise_bfcr(self, state: UnitTestGeneratorState):
        """نقد Branch & Function Coverage Rate"""
        critic_agent = CriticAgent("./prompts/bcfr_critic_agent.md", llm = settings.bcfr_critic)
        criticism = critic_agent.critisize(
            function_to_test=state.function_to_test,
            test_class=state.test_class
        )

        return {"bfcr_rate": criticism.grade, "bfcr_criticism": criticism.criticism}
    
    def criticise_tic(self, state: UnitTestGeneratorState):
        """نقد Test Input Completeness"""
        critic_agent = CriticAgent("./prompts/tic_critic_agent.md")
        criticism = critic_agent.critisize(
            function_to_test=state.function_to_test,
            test_class=state.test_class
        )

        return {"tic_rate": criticism.grade, "tic_criticism": criticism.criticism}

    def criticize_ipr(self, state: UnitTestGeneratorState):
        """نقد Input/Processing/Result"""
        critic_agent = CriticAgent("./prompts/ipr_critic_agent.md", llm=settings.bcfr_critic)
        criticism = critic_agent.critisize(
            function_to_test=state.function_to_test,
            test_class=state.test_class,
            test_execution_result=state.execution_result
        )

        return {"ipr_rate": criticism.grade, "ipr_criticism": criticism.criticism}
    
    def calc_exceptions_rate(self, state: UnitTestGeneratorState):
        """محاسبه نرخ Exception Handling"""
        assertions, exceptions = count_test_statements(code=state.test_class)
        exceptions_rate = exceptions / (assertions + exceptions) if (assertions + exceptions) > 0 else 0
        return {"exceptions_rate": exceptions_rate}

    def judgement(self, state: UnitTestGeneratorState):
        """جمع‌بندی نهایی و تصمیم‌گیری"""
        judgement = llm_agent_structured_output(
            prompt_file_path="./prompts/judje.md",
            output_structure=JudgeOutputStructure,
            llm=settings.judje_llm,
            bfcr_rate=state.bfcr_rate,
            bfcr_criticism=state.bfcr_criticism,
            tic_rate=state.tic_rate,
            tic_criticism=state.tic_criticism,
            ipr_rate=state.ipr_rate,
            ipr_criticism=state.ipr_criticism,
            exceptions_rate=state.exceptions_rate
        )

        return {
            "judgement_problems": judgement.problems,
            "judgement_approval": judgement.approval
        }
    
    def create_graph(self):
        """ایجاد گراف با چهار نود موازی و یک نود جمع‌بندی"""
        
        builder = StateGraph(UnitTestGeneratorState)
        
        builder.add_node("bfcr_critic", self.criticise_bfcr)
        builder.add_node("tic_critic", self.criticise_tic)
        builder.add_node("ipr_critic", self.criticize_ipr)
        builder.add_node("exceptions_calc", self.calc_exceptions_rate)
        
        builder.add_node("final_judgement", self.judgement)
        
        
        builder.add_edge(START, "bfcr_critic")
        builder.add_edge(START, "tic_critic")
        builder.add_edge(START, "ipr_critic")
        builder.add_edge(START, "exceptions_calc")
        
        builder.add_edge("bfcr_critic", "final_judgement")
        builder.add_edge("tic_critic", "final_judgement")
        builder.add_edge("ipr_critic", "final_judgement")
        builder.add_edge("exceptions_calc", "final_judgement")
        
        builder.add_edge("final_judgement", END)
        
        graph = builder.compile()
        
        self.graph = graph


    