# Study Break Timer

A small Python command-line timer that helps you plan a study session and a break.

This is a beginner-friendly open-source project. It uses only Python's built-in `time` module, so no extra packages are needed.

## What it does

1. Asks how long you want to study.
2. Asks how long your break should be.
3. Counts down each period in the terminal.
4. Handles invalid answers and lets you stop with `Ctrl+C`.

## Run it locally

You need Python 3 installed.

```bash
python study_timer.py
```

On some computers, use:

```bash
python3 study_timer.py
```

## Example

```text
Study Break Timer
Press Ctrl+C if you need to stop early.

How many minutes should you study? 25
How many minutes should your break be? 5
```

## Ideas for future improvements

- Add a choice of short, medium, or long sessions.
- Let the user repeat several study rounds.
- Save completed sessions to a text file.
- Add optional sound settings.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
