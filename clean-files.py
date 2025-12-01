import os
import shutil

os.makedirs("semester-1", exist_ok=True)

a = "week-1 week-2 week-3 week-4 week-5 week-6 week-7 week-8 week-9 week-10 misc".split()
d = {
   "week-1/lab-1a": ["hello.py", "double.py", "sqaure.py", "gaelic-score.py", "sweets-per-child.py", "sweets-left-over.py", "most-recent-leap-year.py", "odd-value-or-zero.py", "even-value-or-zero.py", "modulus-113.py"],
   "week-1/lab-1b": ["add-ten-numbers.py", "add-ten-numbers-again.py", "area-of-rectangle.py", "rabbits-everywhere.py", "the-three-digits.py", "add-ten-odd-numbers.py"],
   "week-1/lab-1c": ["day-of-the-year.py", "day-of-the-week.py", "ancestor-count.py", "distance-in-kilometers.py", "three-digit-number.py", "three-digit-binary-number.py", "middle-two-digits.py", "middle-two-digits-swapped.py", "sum-both-digits.py"],
   "week-2/lab-2a": ["echo-string.py", "string-length.py", "how-many-digits.py", "square-area.py", "square-perimeter.py", "rectangle-area.py", "circle-area.py", "equilateral-triangle.py", "isosceles-triangle.py", "right-angled-triangle.py", "swap-two-lines.py", "join-two-lines.py", "classifications.py", "leap-year.py", "is-even.py", "circle-overlaps-origin.py", "picker.py", "pick-digit.py"],
   "week-2/lab-2b": ["weekend.py", "longer-of-two-strings.py", "home-win.py", "fizz-or-buzz.py", "longer-of-three-strings.py", "small-primes.py", "next-hailstone.py", "is-triangle.py", "overlapping-circles.py", "ordinal-indicator.py", "bmi-calculator.py"],
   "week-2/lab-2c": ["sequence-1.py", "sequence-2.py", "sequence-3.py", "sequence-3b.py", "sequence-4.py", "sequence-5.py", "sequence-6.py", "sequence-7.py", "sequence-8.py"],
   "week-3/lab-3a": ["counting-up.py", "counting-up-2.py", "counting-down.py", "counting-down-2.py", "counting-even.py", "counting-odd.py", "counting-seven.py", "counting-multiples.py", "fizz-buzz.py", "hailstone-sequence-1.py", "weird-sequence.py", "fib-n.py", "fib-less-than-n.py"],
   "week-3/lab-3b": ["ten-sum-all.py", "ten-sum-even.py", "ten-sum-positive.py", "ten-sum-absolute.py", "ten-product-all.py", "factorial.py", "ten-smallest.py", "ten-largest.py", "ten-smallest-positive.py", "ten-smallest-even.py", "ten-sum-digits.py", "reverse-ten-digits.py", "palindrome-number.py"],
   "week-4/lab-4-shapes": ["shape-block.py", "shape-square.py", "shape-triangle.py", "shape-cross.py", "shape-diagonal.py", "shape-saltire.py"],
   "week-4/lab-4a": ["three-copies.py", "n-copies.py", "swap-first-and-last.py", "print-vertically.py", "print-vertically-reversed.py", "all-suffixes.py", "sum-digits.py", "reverse-string.py", "remove-spaces.py", "histogram-1.py", "histogram-2.py", "histogram-3.py", "n-copies-2.py", "to-upper-case.py", "to-alternating-caps.py"],
   "week-4/lab-4b": ["sum-five.py", "sum-five-0.py", "sum-five-abs.py", "sum-five-abs-0.py", "sum-five-pos-neg.py", "sum-five-pos-neg-0.py", "higher-lower.py", "higher-lower-0.py", "first-musical-note.py", "first-capital-letter.py", "largest-square.py", "bin-to-dec.py", "dec-to-bin.py", "gcd.py", "dec-to-hex.py"],
   "week-5/lab-5a": ["first-digit.py", "first-capital.py", "first-space.py", "first-non-space.py", "first-number.py", "first-acronym.py", "first-pair.py", "second-number.py", "last-digit.py", "last-number.py", "palindrome-string.py", "parse-float.py", "format-float.py", "parse-date.py", "first-hex-letter.py"],
   "week-5/lab-5b": ["additions-1.py", "additions-2.py", "additions-3.py", "wisconsin-1.py", "wisconsin-2.py", "city-cities.py", "csv-fields.py"],
   "week-6/catch-up-1": ["shape-diamond.py", "ex1-odd-or-even.py", "ex1-count-capitals.py", "ex1-first-fizz-buzz.py", "ca1-largest-hexadecimal.py", "ca1-first-hailstone-pair.py", "longest-monotonic-1.py", "longest-monotonic-2.py"],
   "week-6/catch-up-2": ["caaug-alphabetical-words-2.py", "more-alphabetical-words.py", "repdigits-1.py", "repdigits-2.py", "repdigits-3.py", "box-packing-1.py", "box-packing-2.py", "box-packing-3.py", "box-packing-4.py"],
   "week-7/lab-7a": ["lines-to-list.py", "label-lines.py", "lines-to-list-ints.py", "add-something.py", "copy-args.py", "add-args.py", "even-then-odd.py", "reverse-lines.py", "grep-lines.py", "de-dup-lines.py", "histogram.py"],
   "week-8/lab-8a": ["selection-sort-0.py", "selection-sort-1.py", "selection-sort-2.py", "selection-sort.py", "selection-sort-reverse.py", "selection-sort-strings.py", "median.py", "sorted-by-age.py", "max-elevator.py"],
   "week-8/lab-8b": ["allocate-servers.py", "counting-sort.py", "merge-sorted-lists.py", "selection-sort-again.py", "partition.py", "queue.py", "queue-2.py"],
   "week-9/lab-9a": ["tt-module-codes.py", "tt-module-titles.py", "tt-wednesday.py", "tt-day.py", "tt-total-hours.py", "tt-labs.py", "tt-time-slot.py", "add-and-multiply.py", "right-justified-integers.py", "right-justified-floats.py", "one-sentence-per-line.py", "parse-url.py"],
   "week-9/lab-9b": ["write-hello-1.py", "write-hello-2.py", "write-args.py", "sum-integers-1.py", "sum-integers-3.py", "sum-integers-4.py", "file-names.py", "one-word-per-line.py", "american-dobs.py", "compare-files.py"],
   "week-9/lab-9c": ["list-python-files-1.py", "list-python-files-2.py", "list-python-files-3.py", "backup-files-1.py", "backup-files-2.py", "backup-files-3.py", "remove-backup-files.py", "treasure-hunt.py", "list-all-files.py"]
}

#EDIT THIS IF YOUR HOME FOLDER ISNT WHERE ALL YOUR FILES ARE, E.G. "/users/student/name.surname2/folders its in"
og_location = os.path.expanduser("~")
correct = input(f"is this where you keep your python files? {og_location}\nINPUT y if true: ")

if correct == "y":
   for i in a:
       os.makedirs("semester-1/" + i, exist_ok=True)

   for key in d:
       parent, child = key.split('/')
       new_location = "semester-1/" + os.path.join(parent, child)
       os.makedirs(new_location, exist_ok=True)
       for file in d[key]:
           file = file.strip()
           src = os.path.join(og_location, file)
           dst = os.path.join(new_location, file)
           if os.path.exists(src):
              shutil.move(src, dst)
              print(f"moved {file} to {dst}")
        
