# ArchiFlow — Planning Studio

Open-source, browser-based concept design toolkit for architecture and interior design students. MIT licensed. No external services, account, or installation required to use the calculators.

## Open the app

[Launch ArchiFlow](https://tokkafathi888-cmd.github.io/ArchiFlow/). Alternatively, download the repository, keep the four browser files together and open index.html in a modern browser.

## Planning tools

| Tool | Inputs | Outputs |
| --- | --- | --- |
| Space calculator | Length, width, circulation share of gross, area/person | Gross and net areas, capacity |
| Room schedule | Room name, quantity, net area per room, density, gross circulation share | Area program, GFA, estimated capacity |
| Parking layout | Rectangular site, bay dimensions, aisle, side/end offsets | Two orientation comparisons, schematic parking diagram |
| Site zoning | Site area, building footprint share, floors, pavement and landscape shares | Concept GFA, FAR, land budget |
| Lighting estimator | Area, target lux, fixture lumens/watts, utilization and maintenance factors | Fixture count, estimated average lux, power and power density |
| Slope & levels | Horizontal run, rise, comparison grade | Grade, angle, slope length, required run |
| Shading geometry | Window height, façade-normal solar profile angle, overhang projection | Shade coverage, required projection |
| Finish quantities | Net finish area, tile dimensions, waste, pieces per pack | Required pieces, packs and ordered area |

## Workflow

1. Enter a project name at the top.
2. Select a tool in the sidebar and adjust the example inputs.
3. Results update immediately. Add or remove room types in the room schedule.
4. Use Export results to download a CSV of the active tool (all tools from Overview), or Print / PDF to use your browser's print dialog.
5. The current inputs and project name are stored locally in your browser; clearing browser storage removes them. Nothing is uploaded by the calculator.

## Example checks

- 20 × 15 m with 25% circulation and 2 m²/person: 300 m² gross, 225 m² net, 112 people.
- 25 × 32 m parking site with 2.5 × 5 m bays, 6 m aisles and 2.5 m end clearance: 32 bays in the original orientation (not a compliant layout).
- Site of 6,000 m², 40% footprint, two equivalent floors: 4,800 m² concept GFA and 0.8 FAR.
- Rise of 3 m over a 36 m horizontal run: 8.33% grade; 60 m horizontal run at a 5% comparison grade.
- 100 m² at an assumed 300 lux, 3,000 lm/fixture, 0.6 utilization and 0.8 maintenance factors: 21 fixtures, before a photometric layout is performed.

## Limitations

All results are concept-stage geometry or quantity estimates. No building-code checks, accessibility certification, structural engineering, site survey, sunlight ephemeris or photometric simulation are provided. Numerical defaults are editable examples, not regulatory standards. Parking cannot validate turning movements, accessible spaces, egress, ramps, obstacles or actual road connections. The shading tool uses a user-provided façade-normal solar profile angle, not a geographic sun-path calculation. Verify actual design against applicable codes and specialist review.

## Development

The browser app has no runtime dependencies. The JavaScript calculation engine is separately testable:
- Run `node --test studio-engine.test.js` (Node 22 or newer).
- Original Python CLI is preserved: `python space_calculator.py`.
- Original Python tests: `python -m unittest discover -v`.
- GitHub Actions runs the Python and JavaScript tests on push and pull request.

## Feedback

Use the [student feedback template](https://github.com/tokkafathi888-cmd/ArchiFlow/issues/new/choose) or open a bug report. Do not provide personal or confidential project data. Real student feedback is pending.

## Roadmap

Geographic sun-path and wind analysis, project import/export, more detailed zoning, CAD interoperability and real-world validation.
