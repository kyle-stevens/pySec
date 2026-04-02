import ast
import argparse
import sys
from pathlib import Path
from SecurityVisitor import SecurityVisitor

# Library imports for self test
import os
import pickle
import telnetlib
import hashlib
import random
import yaml

"""
Parses Command Line Arguments to the pySec tool and returns argparse.Namespace containing parsed arguments.
"""
def parseCmdArguments() -> argparse.Namespace:
    # Create Argument Parser and add valid program arguments.
    cmd_parser = argparse.ArgumentParser()

    # Source File Argument stores source file path as string.
    cmd_parser.add_argument(
        '-s', '--source',
        dest='source',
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
def parseFileToAST(source: Path) -> list[ast.Module]:
    # Create Return Array
    ast_objs = []
    
    # Check the Path to ensure it is a file and exists.
    if source.is_dir():
        for source_file in source.rglob('*.py'):
            ast_objs = ast_objs + parseFileToAST(source_file)
    elif not source.exists():
        raise Exception(f"Source File Path parameter {source} does not exist. Please declare a file path that exists.")
    else:
        # Convert the Path object into an absolute path.
        abs_source_path = source.absolute()

        # Start Parsing Tree
        ast_objs.append(
            ast.parse(
                abs_source_path.read_text()
            )
        )

    return ast_objs

def __main__():
    # Get parsed command arguments
    cmds_parsed = parseCmdArguments()

    # Get object containing the abstract syntax tree
    ast_objs = parseFileToAST(
        Path(
            cmds_parsed.source
        )
    )

    # Test Vulnerabilities in python code for security scanner self test
    test = eval('dir')
    test = os.system('dir')
    
    # Create a Security Visitor Object and Traverse Tree
    visitor = SecurityVisitor()
    for tree in ast_objs:
        visitor.visit(tree)
        print(visitor.issues)

if __name__ == '__main__':
    __main__()