# Python Quiz App

A command-line quiz that reads questions from a text file and asks them in random order.

## Features

- Loads questions and answers from a text file
- Shuffles questions using Python's `random` module
- Skips lines without a `|` and prints a warning instead of crashing

## Requirements

- Python 3

## How to Run

```bash
python quiz.py
```

## Question File Format

Add one question per line in `questions.txt`, with the question and answer separated by `|`:

```
What is the capital of India?|New Delhi
What is 5 + 3?|8
```

## Project Structure

```
.
├── quiz.py         # Main program
├── questions.txt   # Questions and answers
└── README.md
```

## What I Learned

- Reading files in Python
- Cleaning and splitting text with `strip()` and `split()`
- Handling badly formatted input
- Using the `random` module
