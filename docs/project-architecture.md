# Project Architecture

## Runtime

The portfolio is a static application. `index.html` contains semantic content and section structure, `assets/css/style.css` provides the responsive visual system, and `assets/js/main.js` provides the mobile menu, active navigation, year display, and reveal behavior.

No backend, database, API, access token, or runtime framework is used.

## Delivery

```text
Developer
  -> git commit
  -> GitHub main branch
  -> GitHub Actions validation
  -> static artifact build
  -> GitHub Pages deployment
  -> public portfolio
```

## Validation

`scripts/validate.py` checks the required HTML structure, duplicate IDs, internal file references, expected CSS and JavaScript assets, keyboard focus styles, and reduced-motion CSS.

The workflow also uses `node --check` to validate JavaScript syntax.

## Security

The workflow declares read-only repository access plus Pages deployment permissions. There are no external scripts, secrets, or credentials. All profile links and resume content remain public-facing information that should be reviewed before deployment.

## Maintenance

- Edit content in `index.html`.
- Edit visual rules in `assets/css/style.css`.
- Edit interactions in `assets/js/main.js`.
- Replace `assets/documents/resume.pdf` with a real resume.
- Update deployment settings and repository placeholders after GitHub repository creation.
