# ArchiFlow

Open-source architectural planning toolkit for students and designers. MIT licensed.

## Try the browser beta
Open `index.html` in a modern browser. No installation or account required. For hosted access, enable GitHub Pages from Settings > Pages > Deploy from a branch > main > / (root).

## Calculators
- Space: enter rectangular dimensions, circulation percentage and area per person. Example: 20 × 15 m, 25% circulation, 2 m²/person gives 300 m² gross, 225 m² usable and 112 people.
- Parking: enter rectangular site dimensions, bay width/depth and aisle width. Example: 25 × 32 m with 2.5 × 5 m bays and 6 m aisles gives 40 spaces before exclusions.

These are preliminary estimates, not building code compliance checks. Parking excludes turning ends, ramps, accessible spaces, columns and setbacks. Diagrams are schematic.

## Python and tests
Run `python space_calculator.py` for the CLI. Run `python -m unittest discover -v` for automated Python tests. GitHub Actions runs tests on pushes and pull requests.

## Feedback
Use the repository Issues tab and Student feedback template. Do not include personal or confidential data. Actual student feedback is pending.

## Roadmap
Solar and wind analysis, zoning, sustainable design, Revit and 3ds Max integration.
