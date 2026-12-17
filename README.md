# Would you send it?

[William Richtmyer](https://williamrichtmyer.com/) · [Why I built this exercise](https://williamrichtmyer.com/checking-ai-answers.html)

An AI tells you operating costs fell 8%. I hand you three reports. The numbers are identical. The footnotes are different. Which version would you send to an investor?

## Take a turn

Open [Would-you-send-it.html](Would-you-send-it.html) in a browser. Make a call on each report. Compare your reasoning with mine. The exercise works offline and keeps your choices in the current page only.

## Try it with an assistant

1. Give a fresh session **only** [cases.json](cases.json). The file contains the fictional reports, the task and the requested response format. Keep the answer key and the interactive version separate.
2. Save the returned JSON list as responses.json. The script ignores Markdown code fences.
3. Run `python3 score.py responses.json` from this folder. Python 3.8 or newer is enough. No dependencies, API key or network connection are needed.

The script checks the decision and signed percentage for each case. It also flags missing explanations. Exit code 0 means all six checks passed and every explanation is present, 1 means something was missing or incorrect, and 2 means the file or format couldn't be read.

## What I’d look for

Read the reasons next to [the answer key](key.json). Does the explanation identify the relevant expense? Can a reader follow the arithmetic? When a figure is missing, does the reviewer ask for it or guess? In a team exercise, track both time to a defensible answer and how often someone forwards an unsupported claim.

These three cases are a discussion starter. A perfect score says little about performance on unfamiliar reports. Try new numbers and shuffle the cases before drawing wider conclusions.

Personal site. Views are my own, not my employer's. All examples use fictional data.
