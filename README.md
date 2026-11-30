# AI Smart Drone Delivery Optimizer

An interactive, browser-based demonstration of a genetic algorithm for finding short closed delivery routes. Click the fictional city map to place delivery waypoints, then launch the optimizer and watch the best-ever route improve.

## Interactive web demo

Live demo: [https://fasiihhh.github.io/ai-drone-delivery-optimizer/](https://fasiihhh.github.io/ai-drone-delivery-optimizer/) *(pending deployment)*

The web application is self-contained and uses relative assets, so it can be hosted directly from the repository root with GitHub Pages. It does not require a Python backend.

![Before optimization](screenshots/before-optimization.png)

![After optimization](screenshots/after-optimization.png)

## Key features

- Responsive desktop and mobile interface with the original dark glass-style visual treatment.
- Click-to-add delivery waypoints on an original fictional city map.
- Closed routes: the final waypoint connects back to the first.
- Elitism and best-ever tracking ensure the displayed best distance never worsens.
- Convergence detection after 500 generations without an improvement.
- Reset support that clears points, timers, routes, and algorithm state.
- Standalone Python engine and Pygame visualizer.

## Technology stack

- HTML, CSS, and vanilla JavaScript for the web app.
- Python 3 and the standard library for the genetic algorithm engine.
- Pygame for the desktop visualization.

## The optimization problem

This is a simplified Traveling Salesperson Problem (TSP). The optimizer must visit every delivery waypoint exactly once and return to the starting waypoint. Distances shown by the web app and Pygame visualizer are **simulated kilometers** using an assumed scale of 0.1 km per map pixel; they are not measurements of a real city.

The genetic algorithm approximates a good route and does not guarantee a globally optimal solution. Results can vary because populations and mutations are randomized.

### Genetic algorithm methodology

1. **Tournament selection** chooses parents by comparing a small random group of routes.
2. **Ordered crossover** copies a route segment from one parent and fills the remaining positions from the other parent while preserving every waypoint occurrence, including duplicate coordinates.
3. **Swap mutation** occasionally exchanges two positions in a route.
4. **Elitism** copies the best route into the next population unchanged.
5. The application separately preserves the best route found across all generations, so a later population cannot make the displayed best-ever distance worse.
6. **Convergence detection** stops after 500 generations without a new best-ever route.

## Installation and execution

Clone or download this repository, then run the browser application by opening `index.html` in a modern browser. For local development, a static server such as VS Code Live Server is optional; no backend is needed.

Run the Python engine:

```bash
python engine.py
```

Install the Pygame dependency and run the visualizer:

```bash
python -m pip install -r requirements.txt
python visualizer.py
```

Close the Pygame window to exit the visualizer.

## Project structure

```text
.
├── index.html       # GitHub Pages-compatible browser application
├── map.svg          # Original fictional city map
├── engine.py        # Importable Python genetic algorithm engine
├── visualizer.py    # Pygame route visualization
├── requirements.txt
├── .gitignore
└── screenshots/     # Actual application captures
```

## Limitations

- This is a simulated routing demonstration, not a real-world flight navigation or drone-control system.
- The assumed map scale is illustrative and does not account for terrain, no-fly zones, weather, battery limits, traffic, or regulations.
- Genetic algorithms are stochastic heuristics: they can find strong solutions but do not prove global optimality.
- The web app uses a fixed population size and convergence threshold for understandable visualization rather than production-scale optimization.
- Pygame requires a local Python environment and is not part of the GitHub Pages deployment.

## Project context

This repository is a cleaned-up, publication-ready copy of a collaborative university project. Contributor names and academic documents are intentionally not included because they were not provided for publication.

No open-source license has been added.
