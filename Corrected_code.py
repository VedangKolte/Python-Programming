def sample_grades(src, dst):
    total = 0
    valid_count = 0
    skipped = 0

    # FIX 1: output file opened with 'w' (original used 'r', so writing failed)
    # FIX 2: 'with' closes both files automatically, even if an error occurs
    with open(src, 'r') as f, open(dst, 'w') as out:
        for line_no, line in enumerate(f, start=1):
            parts = line.strip().split(',')

            # FIX 3: check for exactly 2 parts BEFORE unpacking
            if len(parts) != 2:
                print(f"Skipped line {line_no}: wrong format")
                skipped += 1
                continue

            name, marks = parts

            try:
                # FIX 4: convert marks from text to int
                marks = int(marks.strip())
            except ValueError:
                # FIX 5: catch a SPECIFIC exception and report the reason
                print(f"Skipped line {line_no}: mark is not an integer")
                skipped += 1
                continue

            out.write(f"{name.strip()},{marks}\n")
            total += marks
            valid_count += 1

    print("Lines skipped:", skipped)

    # FIX 6: divide by the count of VALID rows, not len(f)
    if valid_count > 0:
        print("Average:", total / valid_count)
    else:
        print("No valid rows")