# Unit Test Generator for TDD

This tool automatically generates unit tests for Python functions, supporting a **Test-Driven Development (TDD)** workflow. By analyzing the source code of a given function, it creates meaningful test cases that cover typical edge cases, expected outputs, and error conditions.

## Why a Unit Test Generator for TDD?

In TDD, you write tests before writing the actual code. While this practice leads to robust and maintainable software, it can sometimes be time‑consuming to craft all the necessary test cases manually. A unit test generator accelerates this process by:

- **Understanding the function signature** – It reads the input parameters and return type.
- **Generating representative test cases** – Including normal inputs, boundary values, and invalid inputs.
- **Producing ready‑to‑run test code** – The output is a complete test class (e.g., using `unittest` or `pytest`) that you can immediately incorporate into your project.

By using this generator, you can focus on the logic of your functions while ensuring that they are thoroughly tested from the start.

## Installation

1. **Clone the repository** (or download the source files).
2. **Install the required dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

   *If you don't have a `requirements.txt` file yet, create one with the necessary packages (e.g., `graphlib`, `ast`, etc., depending on your actual implementation).*

3. **Set up environment variables**:
The generator uses language models (LLMs) to analyze code and produce tests. You need to provide API credentials and model names via a .env file.
Create a file named .env in the project root and fill in your values:

   ```env
   BASE_URL = "YOUR_OPENAI_BASE_URL"
   API_KEY = "YOUR_OPENAI_API_KEY"
   CODE_WRITER_LLM = "deepseek-coder"
   REFLECTOR_LLM = "gemini-flash-latest"
   CRITIC_LLM = "gemini-flash-latest"
   BCFR_CRITIC = "grok-4-1-fast-reasoning"
   JUDJE_LLM = "gemini-2.5-flash"
   ```
Replace the placeholder values with your actual API endpoint, key, and model names. The exact model strings depend on your LLM provider.


## Usage

The script expects two command‑line arguments:

- **input_file** – Path to the Python source file you want to generate tests for.
- **output_file** – Path where the generated test class will be saved.

Run the generator from the terminal:

```bash
python generate_tests.py <input_file> <output_file>
```

### Example

Suppose you have a file `divide.py` containing a function `divide(a, b)` that you want to test. To generate its unit tests, execute:

```bash
python generate_tests.py ./test_functions/divide.py ./tests/test_divide.py
```

After successful completion, the file `./tests/test_divide.py` will contain a test class (e.g., `TestDivide`) with methods that test various scenarios. You can then run these tests using your preferred test runner:

```bash
pytest ./tests/test_divide.py
```

## How It Works

1. **Parsing** – The tool reads the input Python file and extracts function definitions using the `ast` module.
2. **Analysis** – For each function, it examines parameters, type hints, and docstrings to infer expected behavior.
3. **Generation** – It constructs test methods that cover typical cases: standard inputs, edge values, and expected exceptions.
4. **Output** – The generated test class is written to the specified output file, ready to be used.

---

*Happy TDD!*