Nand2Tetris Project 13: More fun to go
======================================

These are some projects, I made after completing the Nand2Tetris online course.

* All Chars  
  This just renders all available letters, numbers and symbols, that the Hack OS implementation can show.

* ClassInheritance  
  This is a test, how to extend a system class. In this case I extended the String class and added a few extra functions.
  * fromChar: Turn a single character to a string
  * appendString: Append a string after a given string
  * prependString: Prepend a string in front of a given string
  * combineStrings: Chain two strings together
  * substring: Get a substring from the middle of a given string
  * left: Get the first x characters of a given string
  * right: Get the last x characters of a given string

* Heart  
  Draws a picture of a heart.

* ListPic  
  A python script that generates an assembler file, that draws a black and white picture. This was intended as a test, so I can eventually build a game that uses a picture. For example a jigsaw puzzle or a sliding puzzle.

* Maze  
  Generates a random maze. I first intended to make it playable, but the maze is so big that it's almost unsolvable. Print it out and try to solve on paper.

* NandPic  
  Draws a picture of a NAND-Gate.

* NumberNames  
  Converts numbers to spoken numbers. For example 123 becomes "one hundred and twenty three".

* Quine  
  A quine is a program that outputs its own source code without reading the source file. This does exactly that.

* Random  
  A 31-bit pseudo-random-number-generator. Comes with a test suite, so the randomness can be tested.

* Scroll  
  This scrolls the screen when the last line is reached. Could be later used for larger text-based projects. Attention! This includes the Hack OS class "Output.jack". I intentionally deleted everything that you are supposed to build yourself. So you can just copy the two functions into your own code to test this. I included a compiled .hack file that you can run in the emulator.
