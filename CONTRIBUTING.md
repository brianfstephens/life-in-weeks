# Contributing

Thanks for helping. This is a small project with one rule: **keep it a single HTML file with no dependencies**, so anyone can download it, open it and host it anywhere.

## Reporting a problem

Open an issue and say what you expected and what happened. The most helpful details are:

- your browser and whether you're on a phone or a computer
- which view you were in
- whether it happens with `sample/sample-calendar.ics` too

**Please never attach your real calendar file or share a page with your real data in a public issue.** Describe the problem, or make a tiny fictional example that shows it.

## Suggesting a feature

Open an issue describing what you'd like to do and why. Small, focused ideas are easiest to say yes to.

## Making a change

1. Fork the repository and make your change in `index.html`.
2. Open `index.html` in a browser and check all three views, the filters, search, the detail panel and loading `sample/sample-calendar.ics`.
3. If you change the sample data, edit `sample/sample-data.json` and run `python3 tools/build_sample.py`.
4. Keep the sample data fictional, with no real people, places or ticketing details.
5. Add a line to `CHANGELOG.md`.
6. Open a pull request.

## Style

- Plain JavaScript, no frameworks, no build step.
- Anything shown to people is built with text nodes, never raw HTML from event descriptions.
- Prefer clear names over clever code.
