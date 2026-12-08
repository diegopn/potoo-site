# Technical Blueprint

## Purpose and scope
This repository contains the multilingual presentation website and user manuals for the Potoo IDE project.

## Site structure
- _config.yml defines Jekyll settings, the base path, and language routes.
- _layouts/default.html provides shared page structure; _includes/ contains metadata, header, and footer fragments.
- _data/copy.yml stores shared navigation and footer text in three languages.
- index.html, en/, and es/ contain localized landing pages.
- manual/ and its localized routes contain user guidance.
- src/style.css, src/script.js, and src/theme-init.js provide shared presentation and interaction behavior.
- src/assets/images/ contains site identity and illustrations.

## Rendering and maintenance
Jekyll renders pages from source, data, layouts, and includes. GitHub Pages publishes from the root of main; the configured base path keeps routes aligned. Keep the three language routes and manuals synchronized, and describe application features as implemented in the linked project.
