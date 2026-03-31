import ast
import argparse
import sys
from pathlib import Path
from SecurityVisitor import SecurityVisitor

"""
Parses Command Line Arguments to the pySec tool and returns argparse.Namespace containing parsed arguments.
"""
def parseCmdArguments() -> argparse.Namespace:
    # Create Argument Parser and add valid program arguments.
    cmd_parser = argparse.ArgumentParser()

    # Source File Argument stores source file path as string.
    cmd_parser.add_argument(
        '-f', '--source-file',
        dest='source_file',
        help='',
        type=str,
        required=False,
        default='.'
    )

    # Return the argparse.Namespace containing the parsed arguments.
    return cmd_parser.parse_args()

"""
Parses the file passed to the tool into an Abstract Syntax Tree for analysis.
"""
def parseFileToAST(source_file: Path):
    # Check the Path to ensure it is a file and exists.
    if source_file.is_dir():
        raise Exception(f"Source File Path parameter {source_file} is a directory. Please declare a individual file path.")
    if not source_file.exists():
        raise Exception(f"Source File Path parameter {source_file} does not exist. Please declare a file path that exists.")

    # Convert the Path object into an absolute path.
    abs_source_file_path = source_file.absolute()

    # Start Parsing Tree
    ast_obj = ast.parse(
        abs_source_file_path.read_text()
    )

    return ast_obj

def __main__():
    # Get parsed command arguments
    cmds_parsed = parseCmdArguments()

    # Get object containing the abstract syntax tree
    ast_obj = parseFileToAST(
        Path(
            cmds_parsed.source_file
        )
    )

    # Create a Security Visitor Object and Traverse Tree
    visitor = SecurityVisitor()
    visitor.visit(ast_obj)

    print(visitor)

if __name__ == '__main__':
    __main__()