from langgraph.graph import StateGraph, START, END

from core import settings
from utils import llm_agent
from graphs import UnitTestGenerator, CriticJudge
from states import UnitTestGeneratorState, InitiatorState, TestGeneratorState
from agents import agentic_initiate, UnitTestGeneratorAgent

class Router:
    def __init__(self, function_to_test_path: str):
        self.function_to_test_path = function_to_test_path
        self.create_graph()

    @property
    def get_graph(self):
        return self.graph

    def initiate_state(self, state: UnitTestGeneratorState):
        with open(self.function_to_test_path, "r") as f:
            func = f.read()

        initial_state = InitiatorState(function_to_test=func)
        res = agentic_initiate(initial_state)
        return {"function_to_test": res.function_to_test, "test_class": res.test_class}
    
    def reflect_problems(self, state: UnitTestGeneratorState):
        reflect = llm_agent(
            prompt_file_path="./prompts/reflector.md",
            llm = settings.reflector_llm,
            problems = state.judgement_problems
        )

        state.reflect = reflect

        print(state)
        return state
    
    def refactor_test(self, state: UnitTestGeneratorState):
        test_state = TestGeneratorState(
            function_to_test=state.function_to_test,
            test_class=state.test_class,
            suggestions=state.suggestions
        )

        agent = UnitTestGeneratorAgent("./prompts/unittest_refactorer.md",
                                       report_generation_prompt_file_path="./prompts/unit_test_execution_error_reflector.md",
                                    )
        
        agent = agent.create_graph()

        test_state = agent.invoke(test_state)

        state.test_class = test_state["test_class"]

        return state


    
    def check_approval(self, state: UnitTestGeneratorState):
        if(state.judgement_approval):
            return "__end__"
        return "reflector"

    def create_graph(self):
        graph = StateGraph(UnitTestGeneratorState)

        graph.add_node("initiator", self.initiate_state)
        graph.add_node("unit_test_generator", UnitTestGenerator().get_graph)
        graph.add_node("critic_judge", CriticJudge().get_graph)
        graph.add_node("reflector", self.reflect_problems)
        graph.add_node("refactorer", self.refactor_test)

        graph.add_conditional_edges("critic_judge", self.check_approval, 
                                    {
                                        "__end__" : END,
                                        "reflector": "reflector"
                                    }
                                    )
        
        graph.add_edge(START, "initiator")
        graph.add_edge("initiator", "unit_test_generator")
        graph.add_edge("unit_test_generator", "critic_judge")
        graph.add_edge("reflector", "refactorer")
        graph.add_edge("refactorer", "critic_judge")


        self.graph = graph.compile()