import sys
import argparse
from graphs import Router
from states import UnitTestGeneratorState


def main():
    parser = argparse.ArgumentParser(
        description="Generate unit tests for a given Python file."
    )
    parser.add_argument(
        "input_file",
        help="Path to the Python source file for which tests should be generated."
    )
    parser.add_argument(
        "output_file",
        help="Path where the generated test class will be written."
    )
    args = parser.parse_args()

    # Initialize state
    state = UnitTestGeneratorState()

    # Create router with the input file
    router = Router(args.input_file)

    # Invoke the graph and obtain the generated test
    test = router.get_graph.invoke(state)

    # Write the test class to the output file
    with open(args.output_file, 'w') as f:
        f.write(test.test_class)

    print(f"Tests successfully written to {args.output_file}")


if __name__ == "__main__":
    main()