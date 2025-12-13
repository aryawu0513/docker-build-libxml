#!/usr/bin/env python3

makefile_in = "Makefile.am"
makefile_out = "Makefile.am"

# Read the original Makefile.am
with open(makefile_in) as f:
    content = f.read()

# Unity test framework section to add
unity_section = """
## ------------ Unity Test Framework Support -------------
# Pattern rule for Unity test harnesses
tests_%: tests_%.o .libs/libxml2.a unity/unity.o
\t$(CC) $(CFLAGS) $(AM_CFLAGS) $(LDFLAGS) -o $@ tests_$*.o .libs/libxml2.a unity/unity.o -lm

# Build test objects
tests_%.o: tests/tests_%.c
\t$(CC) $(CFLAGS) $(AM_CFLAGS) -I$(srcdir)/include -I. -c -o $@ tests/tests_$*.c

# Clean test artifacts
CLEANFILES += tests_*.o tests_* unity/*.o
## ------------ End Unity Test Framework Support -------------
"""

# Append Unity section at the end
content = content.rstrip() + '\n' + unity_section

# Write patched Makefile.am
with open(makefile_out, "w") as f:
    f.write(content)

print(f"✓ Patched {makefile_out} - Added Unity test support with $(CFLAGS)")