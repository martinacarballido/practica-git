# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## About the user

Martina is an economics student with no programming background. Explain everything in plain language, avoiding technical jargon. When running Git commands or making changes, always describe what each step does and why, as if explaining to someone using Git for the first time.

## Purpose

A Git practice repository for Martina. The goal is learning the basic Git workflow — no code, just Markdown content about economics concepts.

## Workflow being practiced

```
git pull
# edit a file in conceptos/
git add .
git commit -m "descripción del cambio"
git push
```

## Structure

- `conceptos/` — Markdown files, one per economics concept (e.g. `inflacion.md`)
- `README.md` — project description in Spanish

## Conventions

- All content is written in Spanish.
- Commit messages are descriptive and in Spanish, e.g. `"agrego definicion de inflacion"`.
- New concepts go in `conceptos/` as individual `.md` files.
