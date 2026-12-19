# Tasks / Questions

# Task 1: List at least six defects and the consequence of each
1	Output file opened with open(dst, 'r')	out.write() fails with UnsupportedOperation: not writable, so nothing is ever written.
2	Files never closed (no close(), no with)	Files stay open if an error occurs, and written data may be lost.
3	name, marks = line.split(',') sits outside the try	A blank line or a line with two commas gives ValueError and crashes the whole program.
4	total += marks where marks is a string	TypeError, because marks are never converted with int().
5	Bare except: pass	It silently hides every error, so the program looks fine while losing data.
6	len(f) used to find the line count	A file has no length, so TypeError. The average is never printed.
7	Average divides by the wrong count and has no zero check	Wrong average, or ZeroDivisionError if there are no valid rows.
8	Skipped lines are not counted or reported	The requirement to report how many lines were skipped and why is not met.
9	No handling for a missing source file	A wrong file name crashes the program with a raw traceback.

# Task 2:Write the corrected version using with, specific exceptions and correct modes.
The corrected code is been written in the file corrected code_py.

# Task 3:Test your solution with a file containing a blank line, a non-numeric mark and a line with two commas.
The corrected code is been tested with the test grades by the files clean_grades.txt and sample_grades.txt. In which clean_grades.tct fileshas all correct grades with no errors and in sample_grades.txt purposely some errors are been added to ch the code

# Task 4: Checklist of good practices for reliable file-handling code
Use with open(...) so files always close, even after an error.
Choose the correct mode: r to read, w to write (overwrites), a to append.
Never use a bare except: or except: pass. Catch specific exceptions like ValueError and FileNotFoundError.
Keep the try block small, around only the risky code.
Remember that file data is text. Convert with int() or float() and use strip() to remove spaces and \n.
Validate each line (blank, wrong number of fields, bad values) before using it.
Never assume the file exists. Handle FileNotFoundError.
Don't use len() on a file. Count the rows yourself.
Guard against division by zero when calculating averages.
Report problems clearly with the line number and the reason.
Test edge cases: empty file, blank lines, bad data, missing file.

# Analytical Questions

# Q1. What are the main limitations of your solution, and how would you improve it for real-world use?

# Limitations
Simple comma splitting. The code splits each line on commas. A name like "Sharma, Rahul" would be wrongly rejected as having too many fields.
No range check. A mark of -20 or 500 is accepted as valid, even though marks should be between 0 and 100.
Overwrites the output file with no warning. Mode 'w' deletes any existing clean_grades.txt. If the program crashes halfway, the output is left incomplete.
Skipped lines are only printed on screen. Once the terminal closes, the record of what was skipped is gone.
Missing source file is not handled. In the basic version, a wrong file name crashes the program with a traceback.
Duplicate students are not detected. The same name can appear twice and both rows are written.

# Improvements for real-world use
Use Python's csv module, which handles commas inside quoted names and header rows.
Add a range check such as if not 0 <= marks <= 100: and skip those rows with a clear reason.
Write to a temporary file first and rename it only when everything succeeds, or ask before overwriting.
Save skipped lines and reasons to a log file, for example skipped_log.txt.
Wrap the call in try/except FileNotFoundError and PermissionError, and print a friendly message.
Keep a set of names already seen and skip or flag duplicates.


# Q2.Which test cases were the most important for finding errors, and why?
A blank line and a comma (,) were the most important for finding errors, because they play a major role in writing a code in python.