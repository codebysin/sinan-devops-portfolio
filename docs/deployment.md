# Deployment Guide

## Prerequisites

- A GitHub account
- Git installed locally
- A repository containing this portfolio
- GitHub Pages enabled for Actions

## Push and deploy

```bash
git init
git add .
git commit -m "Create DevOps engineer portfolio"
git branch -M main
git remote add origin https://github.com/codebysin/sinan-devops-portfolio.git
git push -u origin main
```

GitHub authentication may use a browser or personal access token. Never place credentials in repository files or workflows.

## GitHub Pages settings

Go to **Settings → Pages → Build and deployment** and select **GitHub Actions**.

The workflow is `.github/workflows/deploy.yml`. It runs on pushes to `main` and manual dispatch. It validates, prepares `_site`, uploads the official Pages artifact, and deploys only from `main`.

## Verify deployment

1. Open **Actions** in the GitHub repository.
2. Confirm **Validate and Deploy Portfolio** completed successfully.
3. Open the run's **Deploy** job.
4. Copy the environment URL only after deployment succeeds.
5. Test desktop and mobile navigation, internal links, and resume download.

The exact public URL depends on the repository name and username.
