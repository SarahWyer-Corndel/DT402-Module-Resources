# DT402 Codespaces Notebooks

**Module:** Developing Data Projects  
**Purpose:** Interactive Jupyter notebooks for hands-on Python learning

---

## Overview

This repository contains the hands-on materials for the DT402 module: a notebook for each Section in Weeks 1–4, the Weeks 5–7 guided dashboard project, and supporting workshop materials.

**Why notebooks?** Jupyter notebooks combine code, outputs, and documentation in a single interactive document, enabling you to learn by doing. You can experiment freely, modify examples, and see immediate results. This accelerates comprehension and builds confidence.

---

## Getting Started

### Step 1: Create Your Own Copy from the Template

1. **Go to the GitHub repository**
   - Open the repository link in your browser
2. **Click the green "Use this template" button**
   - It's near the top of the repository, next to the **Code** button
   - Select **Create a new repository** from the dropdown
3. **Configure your new repository**
   - Choose your own GitHub account as the **Owner**
   - Enter a name for your repository
   - Set the visibility to **Private**. Your reflections will contain your own workplace examples and personal notes, so this repository should not be public
   - Leave "Include all branches" unchecked; you only need the default branch
4. **Click "Create repository"**
   - GitHub creates a complete, independent copy in your account within a few seconds

Now you have your own copy of the repository.

### Step 2: Share Access with Your Coach

Your repository is private, so nobody else, including your coach, can see it by default.

1. Go to your repository on GitHub
2. Click **Settings**
3. Select **Collaborators and teams** in the left sidebar (you may be asked to confirm your password)
4. Click **Add people**
5. Enter your coach's GitHub username or email address and send the invite

Your coach will need to accept the invitation before they can see your repository, so send this early rather than just before a review is due.

### Step 3: Open GitHub Codespaces

1. Click the **Code** button (green button, top right) on your new repository
2. Select the **Codespaces** tab
3. Click **Create codespace on main**
4. Wait for the environment to load (typically 30–60 seconds)

Codespaces automatically configures Python, Jupyter, and all required packages. No manual setup is needed.

### Step 4: Open a Notebook

1. In the Codespaces File Explorer (left sidebar), navigate to the relevant `Week` folder (e.g. `Week 1`)
2. Click on the notebook you wish to open (e.g., `DT402_Week1_Section1.ipynb`)
3. If prompted to select a kernel, choose **Python 3.12**

### Step 5: Run and Edit Cells

- **Run a cell:** click inside it, then press `Shift + Enter` or click the **Run** button
- **Run everything:** click **Run All** in the notebook toolbar to execute all cells top to bottom
- **Modify a cell:** click inside it, change the code, then press `Shift + Enter` again
- **Add a cell:** use the **+ Code** or **+ Markdown** buttons in the toolbar
- **Something broken?** click **Restart** in the toolbar, then re-run from the beginning

**Don't fear errors.** Experimentation is encouraged. If code fails, read the error message, adjust, and re-run. This is how learning happens.

---

## Structure

Notebooks are organised into one folder per week, at the root of this repository:

```
DT402-Module-Resources/
├── README.md (this file)
├── Week 1/
│   ├── DT402_Week1_Section1.ipynb (Introduction to Python programming)
│   ├── DT402_Week1_Section2.ipynb (Setting up your Python environment)
│   ├── DT402_Week1_Section3.ipynb (Python syntax and operations)
│   └── DT402_Week1_Section4.ipynb (Git, GitHub and software development tools)
├── Week 2/
│   ├── DT402_Week2_Section1.ipynb (Python control structures)
│   ├── DT402_Week2_Section3.ipynb (Python functions and modules)
│   └── DT402_Week2_Section4.ipynb (Software development paradigms with Python)
├── Week 3/
│   └── ... (4 notebooks: data structures, NumPy/Pandas, OOP, data visualisation)
├── Week 4/
│   └── ... (4 notebooks: vulnerabilities, incident case studies, secure Python, dependency security)
├── Guided Project (Weather Dashboard)/ (the Weeks 5–7 Flask dashboard project)
├── Workshop 1/, Workshop 2/, Workshop 3/ (materials for facilitated workshop sessions)
└── scripts/ (automation supporting the reflection compilation described below)
```

Week 2 has no `Section 2` notebook: that section's learning is covered elsewhere in the week's content, so the numbering skips from Section 1 to Section 3.

Weeks 1–4 are available now. Weeks 5–7 use the single continuous `Guided Project (Weather Dashboard)` folder rather than separate per-Section notebooks. 

---

## What's Inside a Notebook

Each notebook follows a consistent format:

1. **Introduction:** learning objectives, a time estimate, and context linking to workplace application
2. **Parts:** three or four numbered Parts, each covering one concept through a worked example, a modified task, and a "What just happened?" explanation
3. **Independent Task:** the final Part, asking you to build a solution from requirements rather than modify existing code, with success criteria and a stretch extension
4. **Reflection:** one open-ended question connecting the notebook's concepts to your own workplace (see [Module Challenge Integration](#module-challenge-integration) below)
5. **Summary:** a checklist of what you have done, what the next Section builds on, and the action items for saving, committing, and sharing your work

---

## Module Challenge Integration

Your notebooks are not just practice: they build directly towards your Module Challenge submission.

**Part A: Software Development Portfolio (70%)**
- Your completed notebooks and their Git commit history are your evidence of technical competency
- All notebooks must be committed to your GitHub repository with clear commit messages

**Part B: Software Development Techniques Report (30%)**
- Notebooks document your development process. Comments, modifications, and challenges you resolved along the way are useful material to draw on when writing this report

### How Your Reflections Are Compiled

Most notebook Sections end with a `## Reflection` block: a question, followed by a markdown cell starting with *"Write your responses here."*. Write your answer into that cell in place of the placeholder text and save the notebook as normal.

Every time you push a commit, a GitHub Action automatically:

1. Checks whether any Week notebook you changed has its `## Reflection` cell filled in (an untouched placeholder is skipped, not treated as an answer)
2. Compiles completed reflections for that week into `reflections_Week_<n>.md` inside that week's folder
3. Rebuilds a single `module_reflections.md` at the root of the repository, combining every week that has at least one completed reflection

You don't need to run anything yourself: these files appear and update automatically after you push, so your coach can review your reflections in one place without opening every notebook individually.

---

## Using Notebooks Effectively

- **Run cells sequentially.** Notebooks are designed to be executed top to bottom; running cells out of order can cause errors if later cells depend on variables defined earlier
- **Save frequently.** Codespaces autosaves, but manually save (`Ctrl + S` or `Cmd + S`) after significant changes
- **Comment your modifications.** When experimenting, add comments (`#`) explaining your changes; this supports your portfolio and reflective practice
- **Commit completed notebooks.** Use a clear message naming the week, section, and topic (e.g., "Complete Week 1 Section 2 Python environment setup")

### Common Keyboard Shortcuts

| Action | Windows/Linux | Mac |
|--------|---------------|-----|
| Run cell | `Shift + Enter` | `Shift + Return` |
| Save notebook | `Ctrl + S` | `Cmd + S` |
| Add cell below | `B` (in command mode) | `B` (in command mode) |
| Add cell above | `A` (in command mode) | `A` (in command mode) |
| Delete cell | `D + D` (press twice) | `D + D` (press twice) |
| Edit cell | `Enter` | `Return` |
| Exit edit mode | `Esc` | `Esc` |

**Command mode vs. edit mode:** in command mode (blue cell border) keyboard shortcuts navigate and manipulate cells; in edit mode (green cell border) you type into the cell. Press `Esc` to enter command mode and `Enter` to enter edit mode.

---

## Troubleshooting

| Problem | Try this |
|:--------|:---------|
| Notebook won't open | Refresh the browser, clear the cache, or try a private/incognito window. As a fallback, download the `.ipynb` file and open it in VS Code or JupyterLab locally |
| Code cell produces an error | Read the last line of the error message, check indentation/quotes/parentheses, and restart the kernel if a package seems missing |
| Kernel crashes or freezes | Click **Restart** in the toolbar, or close and reopen the Codespace |
| Outputs don't match what's expected | Click **Run All** to rule out an execution-order issue, and compare your code against the worked example |
| You've found an error or an unclear explanation | Note the notebook name and cell number, then let your Coach know |

For anything not covered here, contact your Coach.

---

## Accessibility

- **Screen readers:** Jupyter notebooks support screen reader navigation; use arrow keys to move between cells
- **Keyboard-only navigation:** all notebook functions are accessible via keyboard shortcuts (see the table above)
- **Visual adjustments:** use browser zoom (`Ctrl +` / `Ctrl -`) for text size, and switch Codespaces between dark and light themes under Settings → Appearance
- **Alternative formats:** if the notebook format itself is inaccessible to you, contact your Coach for alternative materials (e.g., plain Python scripts with detailed comments)

If you encounter an accessibility barrier not covered here, contact your Coach.

---

## Further Reading

- [Official Jupyter Notebook guide](https://jupyter-notebook.readthedocs.io/)
- [Jupyter Notebook tips and tricks (Dataquest)](https://www.dataquest.io/blog/jupyter-notebook-tips-tricks-shortcuts/)
- [Official Python tutorial](https://docs.python.org/3/tutorial/)
- [W3Schools Python reference](https://www.w3schools.com/python/)
- [Real Python tutorials](https://realpython.com/)
- [Getting started with Codespaces](https://docs.github.com/en/codespaces/getting-started)
- [Personalising your Codespace](https://docs.github.com/en/codespaces/customizing-your-codespace)

---

**Document Version:** 1.2  
**Last Updated:** August 2026  
**Questions?** Contact your Coach
