# Workshop 2: Code Cleaning

This folder holds the materials for Workshop 2, a facilitated session where you practise debugging Python code and improving its style and structure. The task is a [rock-paper-scissors](https://en.wikipedia.org/wiki/Rock_paper_scissors) game, taken from an external tutorial. The code runs, but contains several bugs and some awkward design choices.

You can work through this folder as part of a live session with your Coach, or independently at your own pace. Both work equally well: the files are set up so you can compare your own attempt at each stage against a suggested version.

## Before You Start

This folder assumes you already have your own copy of the module repository. If you have not set that up yet, follow [Getting Started in the repository's main README](../README.md#getting-started) first.

Working through Week 3 before this workshop will help, since it covers the Python concepts (control structures, functions) that this exercise builds on.

## How the Files Fit Together

Start with [`rps_v1_original.py`](rps_v1_original.py). Open it, try running it, and see what happens.

Once you have explored the original, the `suggested_improvements/` subfolder contains a sequence of later versions, each one building on the last: `rps_v1.1.py`, `rps_v2.py`, `rps_v3.py`, then `rps_v4.py`. Every file in that subfolder opens with a docstring explaining what changed since the previous version and why, so you can read that explanation once you have made an attempt of your own.

The sequence covers two stages:

- **Getting the code running correctly.** `rps_v1_original.py` through `rps_v2.py` cover finding and fixing the bugs that stop the game from running as intended.
- **Making the code easier to maintain.** `rps_v2.py` through `rps_v4.py` cover restructuring the working code so it is clearer, less repetitive, and easier to change safely.

**Get the most out of this by attempting each stage yourself before opening the next file.** The value of this exercise is in the debugging and refactoring practice, not in reading someone else's answer. Reading a fix straight away tells you what changed, not how to find it, which is the skill the workshop is building.

### Debugging your code

Rather than only reading the code to spot problems, use VS Code's debugger: set a breakpoint where you want execution to pause, step through the code line by line, and inspect variable values as the program runs. This is often faster than working from an error message alone.

See the [VS Code guide to Python debugging](https://code.visualstudio.com/docs/python/debugging) for how to set this up. That page is kept up to date as the interface changes, so it is more reliable than a fixed set of steps here.

### Comparing versions

VS Code's built-in Source Control diff view is a quick way to see exactly what changed between two files, line by line, once you are ready to compare. See the [VS Code guide to viewing diffs](https://code.visualstudio.com/docs/sourcecontrol/overview#_viewing-diffs) for how to use it.

## Connecting This to Your Module Challenge

**Relates to:** MLO3, explain and apply digital tools to develop software artefacts, identifying and solving problems.

You do not need to submit anything from this folder. That said, the debugging and refactoring practice here feeds directly into two parts of your Module Challenge:

- The coding proficiency you build here supports the Weeks 5 to 6 data dashboard project.
- Working through concrete examples of messy code becoming maintainable code gives you material to draw on in Part B of your Module Challenge, when you discuss software development techniques and the value of version control.

## Getting Unstuck

If a file will not run, check the error message against what you already fixed in an earlier version; many issues in this exercise recur in a similar form. For anything you cannot resolve, or if an explanation in a file's docstring is unclear, contact your Coach.
