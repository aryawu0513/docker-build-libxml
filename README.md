## Interactive Bash / Docker Setup

Launch an interactive bash session inside the container:
```bash
./docker-build.sh
podman run -it --rm -v $PWD/libxml2:/libxml2 build-libxml2 /bin/bash
```
redo the things we had in dockefile locally only once for debugging..:
```
./autogen.sh --enable-static --enable-shared
./configure
make
make install
make check
./xmllint --version

cd /unity
gcc -c -fPIC -o unity.o unity.c -I.
``` 

## try a test file
Patch Makefile.am:
```bash

## ------------ Unity Test Framework Support -------------

# Pattern rule for Unity test harnesses - add -lm
tests_%: tests_%.o .libs/libxml2.a unity/unity.o
	$(CC) $(AM_CFLAGS) $(LDFLAGS) -o $@ tests_$*.o .libs/libxml2.a unity/unity.o -lm

# Build test objects
tests_%.o: tests/tests_%.c
	$(CC) $(AM_CFLAGS) -I$(srcdir)/include -I. -c -o $@ tests/tests_$*.c

# Clean test artifacts
clean-unity-tests:
	rm -f tests_*.o tests_* unity/*.o

CLEANFILES += tests_*.o tests_* unity/*.o
## ------------ End Unity Test Framework Support -------------
```

Add an example in /tests/:

```bash
autoreconf -fi #Regenerate Makefile
./configure
make -j19
make tests_parser
./tests_parser
```


## MUll:
```bash
make clean
export CC=clang-14
export C_INCLUDE_PATH="/libxml2:/libxml2/tests:/libxml2/unity"
export CFLAGS="-fpass-plugin=/usr/lib/mull-ir-frontend-14 -g -grecord-command-line -fprofile-instr-generate -fcoverage-mapping"
./configure --enable-static --disable-shared
make -j19 # or just make libxml2.la will make this work. If not Mull will show infinity/no code to mutate/

find . -maxdepth 4 -name "libxml2.a" -print
./.libs/libxml2.a

make tests_parser
make tests_tree
make tests_xlink_linklsLink
./tests_xlink_linklsLink

```
Note if we ever encounter no rule to make. we need to rerun 
./configure --enable-static --disable-shared
make -j10 
because we need to regenerate libxml2.a
