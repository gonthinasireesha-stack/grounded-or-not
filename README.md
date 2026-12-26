# Grounded or not

Check which claims in an AI answer have matching wording in a reference document.
All you need is Python 3.9 or later. The checker runs offline with no packages or
API key.

## Run on Windows

From PowerShell in this folder, run all three examples with one command.

```powershell
python grounded.py
```

Edit the `reference` and `answer` fields in [examples.json](examples.json) to
try your own wording. Use `\n` inside a JSON string to start another line.

To check your own files, save the reference and the answer as UTF-8 plain text.
Put the reference path first.

```powershell
python grounded.py "my reference.txt" "my answer.txt"
```

The output is JSON. Each result contains the claim, its `status`, and its
`evidence`. A supported claim shows a quote copied from the reference. An
unsupported claim shows `no evidence found`.

## How matching works

The checker uses sentences, lines, and list items as claim boundaries. It skips
questions that end in a question mark. It compares each claim with reference
passages, ignoring differences in capitalization, extra whitespace, and a final
period. It returns the first match with the original wording and punctuation.

Paraphrases and claims that require combining passages can come back unsupported.
Use one claim per line when possible. The sentence splitter can misread some
abbreviations. A supported verdict means the reference contains matching wording.

## Run the tests

```powershell
python -B -m unittest -v
```
