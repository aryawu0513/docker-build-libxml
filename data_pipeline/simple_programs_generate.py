from test_gpt5_generation import generate_tests_for_one_libxml_file

# Core library source files for mutation testing
# Excludes: test*.c, run*.c, xmllint.c (CLI), xmlcatalog.c (CLI), shell.c (interactive), lintmain.c (tiny wrapper)
default_progs = [
    # Small-Medium Core Files (good starting points)
    "chvalid",      # 174 - character validation
    "xmlmodule",    # 295 - dynamic modules
    "nanohttp",     # 305 - HTTP support
    "xmlmemory",    # 516 - memory management
    "threads",      # 518 - thread safety
    "xlink",        # 165 - XLink support
    "xpointer",     # 666 - XPointer
    "list",         # 710 - linked lists
    "entities",     # 719 - entity handling
    "dict",         # 1026 - string dictionaries
    "buf",          # 1156 - buffer management
    "globals",      # 1137 - global state
    "xmlstring",    # 1137 - string utilities
    "hash",         # 1297 - hash tables
    "HTMLtree",     # 1314 - HTML tree operations
    "error",        # 1379 - error reporting
    "debugXML",     # 1523 - debug utilities
    "schematron",   # 1998 - Schematron validation
    "c14n",         # 2171 - canonicalization
    "xinclude",     # 2190 - XInclude processing
    "pattern",      # 2359 - pattern matching
    "xmlsave",      # 2681 - XML serialization
    "uri",          # 2777 - URI handling
    "SAX2",         # 2842 - SAX2 interface
    "xmlIO",        # 2902 - I/O abstraction
    "encoding",     # 3003 - character encoding
    
    # Medium-Large Core Files
    "catalog",      # 3719 - XML catalogs
    "parserInternals", # 3748 - parser internals
    "xmlwriter",    # 4553 - XML writer API
    "xmlreader",    # 5403 - streaming reader
    "HTMLparser",   # 6004 - HTML parser
    "xmlschemastypes", # 6129 - schema datatypes
    "xmlregexp",    # 6350 - regular expressions
    "valid",        # 6566 - DTD validation
    
    # Large Core Files (most critical, complex logic)
    "tree",         # 8901 - DOM tree manipulation
    "relaxng",      # 10705 - RELAX NG validation
    "xpath",        # 12121 - XPath evaluation
    "parser",       # 13717 - main XML parser
    
    # Very Large (optional - start with smaller files first)
    # "xmlschemas",   # 28480 - W3C XML Schema validation (HUGE!)
]

if __name__ == "__main__":
    success = 0
    failed = 0
    print(f"{len(default_progs)} files to generate tests for.")
    
    for i, program_name in enumerate(default_progs, 1):
        print(f"\n{'='*70}")
        print(f"Generating tests for libxml2 file: {program_name}")
        print(f"[{i}/{len(default_progs)}] {program_name}")
        print('='*70)
        
        try:
            generate_tests_for_one_libxml_file(program_name)
            success += 1
            print(f"✓ {program_name} DONE")
        except Exception as e:
            failed += 1
            print(f"✗ {program_name} FAILED: {e}")
            import traceback
            traceback.print_exc()
            continue  # Keep going to next program
    
    print(f"\n{'='*70}")
    print(f"SUMMARY: {success} success, {failed} failed")
    print(f"Success rate: {success}/{len(default_progs)} ({100*success//len(default_progs)}%)")
    print('='*70)