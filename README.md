<<<<<<< HEAD
# Muhammed Sinan V — DevOps Engineer Portfolio

A professional, dark-first portfolio for a DevOps Engineer. The site is built with semantic HTML, CSS, and lightweight vanilla JavaScript, and it deploys to GitHub Pages through GitHub Actions.

> GitHub and LinkedIn profiles plus the contact email are configured. Project repositories and live demos should remain placeholders until verified.

## Features

- Responsive navigation and mobile menu
- Active section highlighting and smooth scrolling
- Skills, experience, project, workflow, GitHub, and contact sections
- Reduced-motion support and keyboard focus styles
- Scroll reveal animations
- Automated HTML and asset validation
- Official GitHub Pages Actions deployment

## Technologies

- HTML5
- CSS3
- Vanilla JavaScript
- GitHub Actions
- GitHub Pages
- Python validation script

No framework, backend, database, API token, or paid hosting is required.

## Status badges

Use these badge URLs for the `codebysin/sinan-devops-portfolio` repository:

```markdown
![Deployment workflow](https://github.com/codebysin/sinan-devops-portfolio/actions/workflows/deploy.yml/badge.svg)
![GitHub repository](https://img.shields.io/badge/github-codebysin%2Fsinan--devops--portfolio-181717?logo=github)
![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-222222?logo=github)
![License](https://img.shields.io/badge/license-MIT-blue)
```

These badges become meaningful only after the repository and workflow are configured.

## Directory structure

```text
sinan-devops-portfolio/
├── index.html
├── README.md
├── LICENSE
├── .gitignore
├── assets/
│   ├── css/style.css
│   ├── js/main.js
│   ├── images/project-images/
│   └── documents/resume.pdf
├── .github/workflows/deploy.yml
├── scripts/validate.py
└── docs/
    ├── deployment.md
    └── project-architecture.md
```

## Local setup

Requirements: a modern browser and, for validation, Python 3 and Node.js.

```bash
cd sinan-devops-portfolio
python3 -m http.server 8080
```

Open `http://localhost:8080`.

Run the validation checks locally:

```bash
python3 scripts/validate.py
node --check assets/js/main.js
```

The browser can also open `index.html` directly, although a local server is recommended.

## Update portfolio content

Most personal content is in `index.html`. Update the name, title, location, experience, project descriptions, status labels, email, and social links only where verified.

Do not invent metrics, achievements, responsibilities, dates, or project outcomes.

Project repository links should be real links. If a project is not deployed, leave it labeled as “Live demo: [N/A]” or “[Add link]” rather than claiming it is live.

## Add projects

1. Duplicate a `.project-card` article in `index.html`.
2. Use a verified title and description.
3. Update technology tags.
4. Add a real repository URL only when available.
5. Add `assets/images/project-images/<project>.jpg` when available and lazy-load it if used as a regular image.

## Add or replace the resume

The included PDF is only a placeholder. Replace `assets/documents/resume.pdf` with a real, reviewed resume before publishing. Keep the PDF filename unchanged so the download link continues to work.

## Initialize Git and push

Authentication may be required for GitHub commands. A browser sign-in or personal access token may be needed.

```bash
git init
git add .
git commit -m "Create DevOps engineer portfolio"
git branch -M main
git remote add origin https://github.com/codebysin/sinan-devops-portfolio.git
git push -u origin main
```

On GitHub, create the repository without adding generated README, License, or `.gitignore` files if this local project already contains them.

## Configure GitHub Pages

1. Open the repository on GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, choose **Source: GitHub Actions**.
4. Push to `main` or run **Actions → Validate and Deploy Portfolio → Run workflow**.

A project repository usually publishes at:

`https://codebysin.github.io/sinan-devops-portfolio/`

A repository named `codebysin.github.io` publishes at:

`https://codebysin.github.io/`

If the repository is opened through a subpath, update the canonical URL and Open Graph URL in `index.html`.

## Deployment workflow

The workflow uses least-privilege permissions and official supported actions:

- `actions/checkout@v4`
- `actions/setup-python@v5`
- `actions/configure-pages@v5`
- `actions/upload-pages-artifact@v3`
- `actions/deploy-pages@v4`

The `validate` job checks HTML structure, asset references, internal links, required CSS/JavaScript assets, JavaScript syntax, focus styles, and reduced-motion support. The `build` job creates `_site`, uploads the static artifact, and the `deploy` job publishes it to GitHub Pages.

## Troubleshooting

- **404 after deployment:** confirm Pages uses **GitHub Actions** and wait for the deployment run.
- **Project-path assets missing:** verify paths are relative and there is no leading `/`.
- **Broken internal link:** run `python3 scripts/validate.py`.
- **JavaScript error:** run `node --check assets/js/main.js`.
- **Workflow permission error:** confirm Settings → Actions → General allows workflows and the repository Pages source is GitHub Actions.
- **Environment protected:** verify the `github-pages` environment exists and no required reviewers are blocking deployment.
- **Unverified Pages URL:** do not document or claim a live URL until GitHub Pages deployment has completed successfully.
=======
# sinan-devops-portfolio
A professional DevOps Engineer portfolio built with HTML, CSS and JavaScript, featuring automated CI/CD using GitHub Actions and free deployment through GitHub Pages.  Copy description
>>>>>>> 9291ac3992fbc157613a98bc9503e7d77aaeb291
