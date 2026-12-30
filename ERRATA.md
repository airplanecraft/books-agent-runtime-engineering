# Runtime Lab corrections

## Second edition, December 30, 2026

Chapter 16, exercise 2. The reference audit now checks both the hold action and the approval-mismatch reason. Earlier copies could accept a changed action when the reason stayed the same. Run the chapter tests from this lab folder with Python 3.11.

```sh
python3.11 -m unittest discover -s tests -p "test_ch16.py"
```

Expect two tests. The delivery test also checks a copy with the wrong action.

## First edition, December 2026

 Keep separate copies of earlier labs. The current doctor checks all sixteen chapter entry points.

Some macOS PDF readers drop indentation when copying Python. Use the EPUB or the files in this repository. For Chapter 4, see ch04/rehearse.py. For Chapter 16, --policy takes a .py file and --resume takes an absolute project directory.
