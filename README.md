# data-science-portfolio

Personal data science portfolio, published with GitHub Pages.

- Live site: <https://lyf200262-um.github.io/Data-Science-Portfolio/>
- Entry file: `index.md` (GitHub Pages renders it as the website's homepage)
- Featured project: [data-science-project](https://github.com/lyf200262-um/data-science-project)

## Structure

```
├── index.md                  # portfolio homepage (name, skills, project showcase, feedback record)
├── images/                   # figures used on the homepage
└── scripts/make_figures.py   # regenerates the flight-data figures from the project dataset
```

## Reproducing the figures

```bash
git clone https://github.com/lyf200262-um/Data-Science-Portfolio.git
git clone https://github.com/lyf200262-um/data-science-project.git
cd Data-Science-Portfolio
python -m pip install pandas matplotlib
python scripts/make_figures.py ../data-science-project
```

The script reads `Datasets/flight_tracking.csv` from the project clone and rewrites
`images/flight_density.png` and `images/flight_tracks.png`.

## Notebooks

The `CISC7204 Assgn01 ...` notebooks are the module exercises behind the featured
analysis; they are kept here so that the portfolio shows the work as well as the result.
