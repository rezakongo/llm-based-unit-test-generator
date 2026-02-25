from langgraph.graph import START, END, StateGraph

from states import TestCombinerState
from utils import llm_agent, execute_test_code
from core import settings

class UnitTestCombinerAgent:
    def __init__(self, test_generation_prompt_file_path: str, report_generation_prompt_file_path: str):
        self.test_generation_prompt_file_path = test_generation_prompt_file_path
        self.report_generation_prompt_file_path = report_generation_prompt_file_path

    def generate_unit_test(self, state: TestCombinerState) -> TestCombinerState:
        generated_unit_test = llm_agent(prompt_file_path=self.test_generation_prompt_file_path,
                                        llm=settings.code_writer_llm,
                                        function_to_test=state.function_to_test,
                                        assertions_test_class=state.assertions_test_class,
                                        exceptions_test_class=state.exceptions_test_class,
                                        execution_error=state.execution_result,
                                        execution_error_report=state.execution_error_report
                                        )
        
        state.test_class = generated_unit_test
        
        return state

    def check_unit_test_execution(self, state: TestCombinerState):
        execution_result = execute_test_code(function_to_test=state.function_to_test, test_class=state.test_class)
        state.execution_result = execution_result.execution_result
        state.execution_approved = execution_result.execution_status

        return state

    def generate_report(self, state: TestCombinerState):
        generated_report = llm_agent(
            prompt_file_path = self.report_generation_prompt_file_path,
            llm = settings.reflector_llm,
            function_to_test = state.function_to_test,
            test_class = state.test_class,
            test_execution_result = state.execution_result
        )

        state.execution_error_report = generated_report
        
        return state

    def make_decision_to_regenerate(self, state: TestCombinerState):
        if(state.execution_approved):
            return "__end__"
        
        return "reflector"
    
    def create_graph(self):
        graph = StateGraph(TestCombinerState)

        graph.add_node("unit_test_generator", self.generate_unit_test)
        graph.add_node("unit_test_execution_checker", self.check_unit_test_execution)
        graph.add_node("execution_error_reflector", self.generate_report)

        graph.add_conditional_edges("unit_test_execution_checker",
                                    self.make_decision_to_regenerate,
                                    {
                                        "__end__": END,
                                        "reflector": "execution_error_reflector"
                                    }
                                    )
        
        graph.add_edge(START, "unit_test_generator")
        graph.add_edge("unit_test_generator", "unit_test_execution_checker")
        graph.add_edge("execution_error_reflector", "unit_test_generator")

        return graph.compile()