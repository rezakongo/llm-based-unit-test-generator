from camelcase import CamelCase
from langchain_core.prompts import PromptTemplate

from states import InitiatorState
from utils import extract_function_name

def agentic_initiate(initiator_state: InitiatorState):
    function_name = extract_function_name(initiator_state.function_to_test)

    c = CamelCase()
    class_name = function_name.replace("_", " ")
    class_name = c.hump(class_name)
    class_name = "Test"+class_name.replace(" ","")

    with open('./templates/test_class_template.txt', 'r', encoding='utf-8') as file:
        test_class_template = file.read()

    test_class_template = PromptTemplate.from_template(test_class_template)

    test_class = test_class_template.format(
        class_name=class_name,
        function=function_name
    )

    initiator_state.function_name = function_name
    initiator_state.test_class = test_class

    return initiator_state