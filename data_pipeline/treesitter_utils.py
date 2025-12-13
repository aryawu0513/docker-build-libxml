from pathlib import Path
from tree_sitter import Language, Parser, Query, QueryCursor
import tree_sitter_c as tsc

CLANG=Language(tsc.language())
CPARSER=Parser(CLANG)

FUNC_DECL="""
(
  (function_definition
    declarator: (
      function_declarator
        declarator: (identifier) @function.name
        (#eq? @function.name "{name}")
    )
    body: (compound_statement) @function.body
  ) @function.decl
)
"""
FUNC_CALL="""
(call_expression (identifier) @func.name) @call
"""

def get_function_decl(function_name: str, file_path_or_text: Path | str) -> str:
    """
    Find a function with the given name
    """
    if isinstance(file_path_or_text, Path):
        text = file_path_or_text.read_bytes()
    else:
        text = file_path_or_text
    tree = CPARSER.parse(text)
    query = Query(CLANG, FUNC_DECL.format(name = function_name))
    captures = QueryCursor(query).captures(tree.root_node)["function.decl"]
    if len(captures) < 1:
        raise ValueError(f"Function {function_name} not found")
    elif len(captures) > 1:
        print(f"Warning: Found {len(captures)} definitions of {function_name}, using first one")
    
    return captures[0].text.decode()

def get_function_helper_names(function_body: str) -> list[str]:
    tree = CPARSER.parse(function_body.encode())
    query = Query(CLANG, FUNC_CALL)
    captures = QueryCursor(query).captures(tree.root_node)
    if not captures:
        return []
    calls = []
    for c in captures["func.name"]:
        calls.append(c.text.decode())
    return calls

def get_function_helpers(function_body: str, file_path: Path) -> list[str]:
    helper_names = get_function_helper_names(function_body)
    helpers = []
    for name in helper_names:
        try:
            found = get_function_decl(name, file_path)
        except:
            # not trying very hard to fetch helpers from any other files for now
            continue 
        if found:
            helpers.append(found)
    return helpers

def extract_file_preamble(file_path: Path) -> str:
    """
    Extract file header: comments, #defines, #includes.
    Stops at first blank line after the last #include.
    
    Returns:
        String containing the preamble
    """
    with open(file_path, 'r') as f:
        lines = f.readlines()
    
    preamble_lines = []
    last_include_index = -1
    
    for i, line in enumerate(lines):
        stripped = line.strip()
        
        # Track last #include
        if stripped.startswith('#include'):
            last_include_index = i
        
        # Keep going while we see:
        # - Comments (/* or //)
        # - Preprocessor directives (#define, #include, #ifdef, etc.)
        # - Blank lines (but only up to the end of includes)
        if (stripped.startswith('/*') or 
            stripped.startswith('//') or
            stripped.startswith('#') or
            stripped == '' or
            '*' in stripped):  # Part of multi-line comment
            preamble_lines.append(line)
        else:
            # Hit something that's not a comment/directive
            # If we've seen includes and hit a blank line, stop
            if last_include_index >= 0 and i > last_include_index:
                break
    
    # Find first blank line after last #include
    if last_include_index >= 0:
        for i in range(last_include_index + 1, len(preamble_lines)):
            if preamble_lines[i].strip() == '':
                preamble_lines = preamble_lines[:i+1]
                break
    
    return ''.join(preamble_lines)


def construct_function_context(function_name: str, file_path: Path) -> str:
    extracted_preamble = extract_file_preamble(file_path)
    decl = get_function_decl(function_name, file_path)
    helpers = get_function_helpers(decl, file_path)
    constructed_context = "\n\n".join([extracted_preamble, decl] + helpers)
    return constructed_context

if __name__ == "__main__":
    module_name = "libxml2"
    data_pipeline_dir = Path(__file__).parent
    libxml_dir = data_pipeline_dir.parent / module_name
    source_file_path = libxml_dir / "valid.c"
    function_name = "vstateVPush"
    constructed_context = construct_function_context(function_name, source_file_path)
    
    output_file_path = "valid_constructed.c"
    with open(output_file_path, 'w') as f:
        f.write(constructed_context)
    print(f"Modified code with necessary context only written to {output_file_path}")