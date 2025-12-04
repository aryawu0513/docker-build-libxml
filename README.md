## Interactive Bash / Docker Setup

Launch an interactive bash session inside the container:
```bash
./docker-build.sh
podman run -it --rm -v $PWD/libxml2:/libxml2 build-libxml2 /bin/bash
```
redo the things we had in dockefile locally:
```
./autogen.sh --enable-static --disable-shared
./configure --enable-static --disable-shared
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
./configure --enable-static --disable-shared

make tests_parser
./tests_parser
```