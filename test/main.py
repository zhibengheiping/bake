"""
>>> bake("-f", "multi.bk") # doctest: +ELLIPSIS, +NORMALIZE_WHITESPACE
  + Exception Group Traceback (most recent call last):
  ...
  | ExceptionGroup: 1 error generated. (1 sub-exception)
  +-+---------------- 1 ----------------
    | Traceback (most recent call last):
    |   File "multi.bk", line 4, in <module>
    |     build(simple)("test.o")
    |   File "multi.bk", line 2, in simple
    |     return Rule(provides=(PWD/output,))
    |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    | Note: previous rule generates 'test.o'
    |
    | The above exception was the direct cause of the following exception:
    |
    | Traceback (most recent call last):
    |   File "multi.bk", line 5, in <module>
    |     build(simple)("test.o")
    |   File "multi.bk", line 2, in simple
    |     return Rule(provides=(PWD/output,))
    |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    | Error: multiple rule generates 'test.o'
    +------------------------------------
>>> bake("-f", "cycle.bk", "a.o") # doctest: +ELLIPSIS, +NORMALIZE_WHITESPACE
Traceback (most recent call last):
  File "cycle.bk", line 4, in <module>
    build(simple)("a.o", "b.o")
  File "cycle.bk", line 2, in simple
    return Rule(provides=(PWD/output,), depends=(PWD/input,))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Note: 'a.o' depends on 'b.o'
<BLANKLINE>
The above exception was the direct cause of the following exception:
<BLANKLINE>
Traceback (most recent call last):
  File "cycle.bk", line 5, in <module>
    build(simple)("b.o", "c.o")
  File "cycle.bk", line 2, in simple
    return Rule(provides=(PWD/output,), depends=(PWD/input,))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Note: 'b.o' depends on 'c.o'
<BLANKLINE>
The above exception was the direct cause of the following exception:
<BLANKLINE>
Traceback (most recent call last):
  File "cycle.bk", line 6, in <module>
    build(simple)("c.o", "a.o")
  File "cycle.bk", line 2, in simple
    return Rule(provides=(PWD/output,), depends=(PWD/input,))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Note: 'c.o' depends on 'a.o'
<BLANKLINE>
The above exception was the direct cause of the following exception:
<BLANKLINE>
Traceback (most recent call last):
  ...
Error: cycle detected
>>> bake("-f", "cycle.bk", "b.o") # doctest: +ELLIPSIS, +NORMALIZE_WHITESPACE
Traceback (most recent call last):
  File "cycle.bk", line 5, in <module>
    build(simple)("b.o", "c.o")
  File "cycle.bk", line 2, in simple
    return Rule(provides=(PWD/output,), depends=(PWD/input,))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Note: 'b.o' depends on 'c.o'
<BLANKLINE>
The above exception was the direct cause of the following exception:
<BLANKLINE>
Traceback (most recent call last):
  File "cycle.bk", line 6, in <module>
    build(simple)("c.o", "a.o")
  File "cycle.bk", line 2, in simple
    return Rule(provides=(PWD/output,), depends=(PWD/input,))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Note: 'c.o' depends on 'a.o'
<BLANKLINE>
The above exception was the direct cause of the following exception:
<BLANKLINE>
Traceback (most recent call last):
  File "cycle.bk", line 4, in <module>
    build(simple)("a.o", "b.o")
  File "cycle.bk", line 2, in simple
    return Rule(provides=(PWD/output,), depends=(PWD/input,))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Note: 'a.o' depends on 'b.o'
<BLANKLINE>
The above exception was the direct cause of the following exception:
<BLANKLINE>
Traceback (most recent call last):
  ...
Error: cycle detected
>>> bake("-f", "cycle.bk", "c.o") # doctest: +ELLIPSIS, +NORMALIZE_WHITESPACE
Traceback (most recent call last):
  File "cycle.bk", line 6, in <module>
    build(simple)("c.o", "a.o")
  File "cycle.bk", line 2, in simple
    return Rule(provides=(PWD/output,), depends=(PWD/input,))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Note: 'c.o' depends on 'a.o'
<BLANKLINE>
The above exception was the direct cause of the following exception:
<BLANKLINE>
Traceback (most recent call last):
  File "cycle.bk", line 4, in <module>
    build(simple)("a.o", "b.o")
  File "cycle.bk", line 2, in simple
    return Rule(provides=(PWD/output,), depends=(PWD/input,))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Note: 'a.o' depends on 'b.o'
<BLANKLINE>
The above exception was the direct cause of the following exception:
<BLANKLINE>
Traceback (most recent call last):
  File "cycle.bk", line 5, in <module>
    build(simple)("b.o", "c.o")
  File "cycle.bk", line 2, in simple
    return Rule(provides=(PWD/output,), depends=(PWD/input,))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Note: 'b.o' depends on 'c.o'
<BLANKLINE>
The above exception was the direct cause of the following exception:
<BLANKLINE>
Traceback (most recent call last):
  ...
Error: cycle detected
>>> bake("-f", "simple.bk", "tesr.o") # doctest: +ELLIPSIS, +NORMALIZE_WHITESPACE
  + Exception Group Traceback (most recent call last):
  ...
  | ExceptionGroup: 1 error generated. (1 sub-exception)
  +-+---------------- 1 ----------------
    | NameError: target 'tesr.o' is not defined. Did you mean: 'test.o'?
    +------------------------------------
>>> bake("-f", "scope.bk")
>>>
"""

import sys
from subprocess import run, PIPE

def bake(*args):
    print(run((sys.executable, "-m", "bake")+args, text=True, stderr=PIPE).stderr, end='')
