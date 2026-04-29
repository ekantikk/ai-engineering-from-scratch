# 📚 My Learning Work

This folder contains all your code, notes, and projects as you progress through the AI Engineering from Scratch course.

## 📂 Folder Structure

- **`exercises/`** — Code solutions for lessons and exercises
- **`notes/`** — Your personal notes and summaries for each phase
- **`projects/`** — Capstone and phase projects you build

## 🎯 How to Use

### Creating Notes for a Phase
```bash
touch notes/phase-00-setup.md
# Or for a specific lesson:
touch notes/phase-00-lesson-01-environment.md
```

### Saving Exercise Code
```bash
# Save your exercise solutions organized by phase
# Example: exercises/phase-00/lesson-01-setup.py
mkdir -p exercises/phase-00
touch exercises/phase-00/lesson-01-setup.py
```

### Starting a Phase Project
```bash
# Create project folder for each phase
mkdir -p projects/phase-00-setup
cd projects/phase-00-setup
# Add your code here
```

## 📝 Git Workflow

After each lesson, commit your progress:

```bash
# Stage your work
git add my-work/

# Commit with a message
git commit -m "Phase 00 Lesson 01: Environment setup complete"

# View your learning journey
git log --oneline
```

## 🔄 Resuming Your Learning

1. Check the main **`LEARNING_PROGRESS.md`** file in the repo root
2. Find which phase/lesson you last completed
3. Open this folder and continue from there

## 🧭 Interactive Lesson Reader

You can read lessons interactively with the script below:

```bash
cd ~/ai-engineering-from-scratch
python scripts/interactive_lesson_reader.py
```

If you want to open a specific lesson directly:

```bash
python scripts/interactive_lesson_reader.py phases/00-setup-and-tooling/02-git-and-collaboration
```

Use the following keys while reading:
- `Enter` → next section
- `b` or `p` → previous section
- `s` → show table of contents
- `q` → quit

Good luck! 🚀
