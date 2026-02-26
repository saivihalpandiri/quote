# How to Push to GitHub

This document explains the steps taken to prepare and push this project to GitHub.

## 1. Initializing Git
The repository was initialized as a Git repository using:
```bash
git init
```

## 2. Configuring Git User
Since your system did not have a default Git identity configured, we set it up locally for this repository:
```bash
git config user.name "saivi"
git config user.email "saivi@example.com"
```
*(You can change these globally later using `git config --global user.name` and `git config --global user.email`)*

## 3. Adding and Committing Files
We added all files to the staging area and committed them:
```bash
git add .
git commit -m "Initial commit"
```

## 4. Pushing to GitHub (Next Steps)
To actually upload your code, you need an empty repository on GitHub to push to.

1. Go to [GitHub](https://github.com) and create a **New repository**.
2. Give it a name (e.g., `quote`), and **leave the initialization options unchecked** (do not add a README, .gitignore, or license).
3. Click **Create repository**.
4. Copy the URL of your new repository.
5. Run the following commands in your terminal, replacing `<YOUR_GITHUB_REPOSITORY_URL>` with the URL you just copied:

```bash
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```
