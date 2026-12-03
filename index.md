---
title: LI YINGFANG — Data Science Portfolio
layout: default
---

# LI YINGFANG — Data Science Portfolio

Hi! I am LI YINGFANG, a master's student at the University of Macau (CISC7204 Data Visualization). I enjoy turning raw data into clear, readable pictures — geospatial maps, statistical charts, and density views of movement data.

## Technical Skills

- **Languages & tools:** Python, Git/GitHub, Jupyter Notebook
- **Data:** Pandas, NumPy, SciPy
- **Visualization:** Matplotlib, hexbin density, colour-encoded scatter, choropleth / Voronoi / dot-density maps
- **Currently learning:** interactive mapping, dashboard design, NLP applications

## Project Showcase

### Geospatial Data Visualization with Python

**Research question:** How can Python be used to explore and communicate patterns in geospatial data — flight positions, city point clouds, and administrative boundaries?

![US state choropleth](images/choropleth.png)
*Choropleth of US census areas by state, built from state boundary geometry with Matplotlib. It shows how an administrative base layer is prepared before any regional comparison.*

![Flight position density](images/flight_density.png)
*Hexbin density of 33,766 recorded ADS-B positions over northern England airspace. A power colour scale keeps the sparse approach paths visible next to the dense terminal area.*

![Altitude-encoded positions](images/flight_tracks.png)
*Every recorded position coloured by altitude (2,325–44,975 ft). Cruise traffic appears as high-altitude streaks crossing the region, while the purple cluster near 53.7°N, 1.4°W marks low-altitude movement around the airport.*

**Findings:** The project builds a reproducible pipeline (Pandas → SciPy Voronoi → Matplotlib) that renders point-density views, altitude-encoded positions, choropleths, Voronoi tessellations, and track animations from flight and city data. Two patterns are visible in the figures above: positions concentrate around a single terminal area while cruise tracks cross it at 30,000 ft and above, and the same records support both a density view and an altitude view without any re-processing. The work also exposed a classic data-quality trap: case-sensitive filtering silently returned zero matches on an all-lowercase city-name column, fixed by normalizing case before filtering.

- **Project repository:** [github.com/lyf200262-um/data-science-project](https://github.com/lyf200262-um/data-science-project)
- **Status:** Completed (ongoing refinements planned — interactive filtering and dashboard-style layers)
- **Last updated:** 3 December 2026

## Feedback Received and How It Was Addressed

- **Peer review, October 2026 (classmate walkthrough of the site).** The feedback was that the page listed outputs without explaining why each figure mattered or how a reader could reproduce it. Response: commit `6f283d7` — added the Jekyll page title so the site reads as a portfolio rather than a file listing, added this feedback record and the "Improvements & Next Steps" section, and made the reproduction path explicit.
- **Self-check of the rendered site, December 2026.** The exported track animation displayed as an empty axes frame in the browser, so a reader could not see any evidence in it. Response: the animation was replaced by two static figures generated from the same dataset — a hexbin density view and an altitude-encoded position view — with the generating script kept alongside the repository. The figures above are the replacements.

## Improvements & Next Steps

1. Make the visualizations interactive (e.g., Plotly/Bokeh) instead of static images.
2. Add 1–2 more completed projects from different domains (NLP, statistics) to show breadth.
3. Apply a custom Jekyll theme and CSS for a more polished look.
4. Add a short video walkthrough of the analysis.

## Contact

- GitHub: [lyf200262-um](https://github.com/lyf200262-um)
