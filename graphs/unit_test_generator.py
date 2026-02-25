from langgraph.graph import StateGraph, START, END

from states import UnitTestGeneratorState, TestGeneratorState, TestCombinerState
from agents import UnitTestGeneratorAgent, UnitTestCombinerAgent

class UnitTestGenerator:
    def __init__(self):
        self.create_graph()

    def generate_independent_unittest(self, state: UnitTestGeneratorState,
                                      mock_generation_prompt_file_path: str,
                                      test_generation_prompt_file_path: str,
                                      is_exception: bool):
        
        mock_state = TestGeneratorState(
            function_to_test=state.function_to_test,
            test_class=state.test_class,
            suggestions=state.suggestions
        )
        
        mock_agent = UnitTestGeneratorAgent(
            test_generation_prompt_file_path=mock_generation_prompt_file_path,
            report_generation_prompt_file_path="./prompts/unit_test_execution_error_reflector.md",
        )

        mock_agent = mock_agent.create_graph()
        mock_state = mock_agent.invoke(mock_state)

        test_state = TestGeneratorState(
            function_to_test=mock_state['function_to_test'],
            test_class=mock_state['test_class'],
            suggestions=state.suggestions
        )

        test_agent = UnitTestGeneratorAgent(
            test_generation_prompt_file_path=test_generation_prompt_file_path,
            report_generation_prompt_file_path="./prompts/unit_test_execution_error_reflector.md",
        )
        
        test_agent = test_agent.create_graph()
        test_state = test_agent.invoke(test_state)

        if is_exception:
            state.exceptions_test_class = test_state["test_class"]
        else:
            state.assertions_test_class = test_state["test_class"]
            
        return state
    
    def combine_unittests(self, state: UnitTestGeneratorState):
        test_state = TestCombinerState(
            function_to_test=state.function_to_test,
            assertions_test_class=state.assertions_test_class,
            exceptions_test_class=state.exceptions_test_class,
            suggestions=state.suggestions
        )

        test_agent = UnitTestCombinerAgent(
            test_generation_prompt_file_path="./prompts/unittest_combiner.md",
            report_generation_prompt_file_path="./prompts/unit_test_execution_error_reflector.md",
        )

        test_agent = test_agent.create_graph()
        test_state = test_agent.invoke(test_state)

        state.test_class = test_state["test_class"]
        state.execution_result = test_state["execution_result"]
        return state
    
    def create_graph(self):
        # Create partial functions that include self as the first argument
        assertions_generator = lambda state: self.generate_independent_unittest(
            state, 
            mock_generation_prompt_file_path="./prompts/assertions_mock_generator.md", 
            test_generation_prompt_file_path="./prompts/assertions_test_generator.md",
            is_exception=False
        )
        
        exceptions_generator = lambda state: self.generate_independent_unittest(
            state, 
            mock_generation_prompt_file_path="./prompts/exceptions_mock_generator.md", 
            test_generation_prompt_file_path="./prompts/exceptions_test_generator.md",
            is_exception=True
        )

        self.graph = StateGraph(UnitTestGeneratorState)

        self.graph.add_node("assertions_generator", assertions_generator)
        self.graph.add_node("exceptions_generator", exceptions_generator)
        self.graph.add_node("test_combiner", self.combine_unittests)

        self.graph.add_edge(START, "assertions_generator")
        self.graph.add_edge("assertions_generator", "exceptions_generator")
        self.graph.add_edge("exceptions_generator", "test_combiner")
        self.graph.add_edge("test_combiner", END)

        self.graph = self.graph.compile()

    @property
    def get_graph(self):
        return self.graph