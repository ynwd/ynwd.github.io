---
title: Pragmatic Sequence: from Git to Deploy on GCE
subtitle: I learned that an app is not born from one big technology. It is born from small steps in order. Start with safe code, build a real interface, add a backend only when needed, then deploy. Stop at each step once the app is useful.
description: I learned that an app is not born from one big technology. It is born from small steps in order. Start with safe code, build a real interface, add a backend only when needed, then deploy. Stop at each step once the app is useful.
descripsi: I learned that an app is not born from one big technology. It is born from small steps in order. Start with safe code, build a real interface, add a backend only when needed, then deploy. Stop at each step once the app is useful.
date: 2026-12-27
status: published
author: ynwd
avatar: https://github.com/ynwd.png?size=64
---
# Pragmatic Sequence: from Git to Deploy on GCE

📅 December 27, 2026

I learned that an app is not born from one big technology. It is born from small steps in order. Start with safe code, build a real interface, add a backend only when needed, then deploy. Stop at each step once the app is useful.

## 1. Start with Git, not with a framework

The first step is to save small changes. Without history, one mistake can erase a day of work. With small commits, reviewing a coding assistant's output is easy. Git gives a safety net.

What I use:

- `init`, `clone`, `status`, `add`, and `commit`.
- `log`, `diff`, `.gitignore`, and undoing changes.
- Branching, merging, and resolving simple conflicts.
- Remotes, `push`, `pull`, and a basic GitHub workflow.

Why: without change history, mistakes are hard to undo and collaboration becomes risky. Small commits make reviewing a coding assistant's output safer.

Prompt & vibe coding practice: ask a coding assistant for small changes, then check the diff and fix the result before committing.

## 2. Build one page that people use

After the code is safe, I build one simple page. HTML gives structure, CSS and Tailwind shape the layout, JavaScript makes it alive. The goal is not beauty, but use.

What I use:

- HTML: document structure, semantics, forms, and accessibility.
- CSS: selectors, flexbox, grid, and responsive layout.
- Tailwind CSS: utility classes for fast layout.
- JavaScript: data types, functions, DOM, events, async, and `fetch`.

Why: every web framework is built on these three. Learning the basics first prevents blind dependence on tools. One real page teaches structure, layout, and interaction at once.

Goal: the app opens, accepts input, and shows results.

## 3. Add TypeScript and React when the pain is real

If the interface becomes complex, types prevent bugs and components help with state. If it is still simple, I skip this step.

What I use:

- TypeScript: basic types, interfaces, and project setup.
- React.js: components, props, state, and hooks.
- Routing, forms, and API integration.

Why: types prevent bugs as code grows, and components help with complex state. But adding them too early only adds burden. Add them when the pain is real.

## 4. Backend only when data must be stored

I do not build a large server from the start. Small endpoints are enough. Pick one stack and stay focused.

What I use:

- Node.js/Bun/Nest.js: runtime, HTTP server, REST API, and project structure.
- Golang: basic syntax, HTTP server, and backend project structure.

Why: a backend adds cost, complexity, and attack surface. Start with small endpoints. Pick one stack to stay focused, not microservices on day one. A simple REST API is enough for most apps.

## 5. Deploy to a small free server

A local app gives no value if no one can reach it. A small free instance is enough to start. Run it as a service, enable HTTPS, and watch the cost.

What I use:

- Create a free GCE instance (e2-micro) and do initial setup.
- Configure the OS, SSH, and firewall.
- Deploy the web app and run it as a service.
- Domain, reverse proxy, and HTTPS.
- Basic monitoring and keeping costs free.

Why: an app that cannot be reached gives no value. A small free instance is enough to start. Running it as a service with HTTPS makes it stable and safe. Monitoring prevents surprise costs.

## Pragmatic principles

1. Start with the simplest solution.
2. Measure impact before adding complexity.
3. Refactor based on evidence, not speculation.
4. Use a coding assistant, but always review the result.

Why: unnecessary complexity slows change and hides bugs. Evidence-based decisions keep direction clear.