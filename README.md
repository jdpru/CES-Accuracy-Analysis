<a id="readme-top"></a>

<br />
<div align="center">
  <a href="https://github.com/jdpru/CES-Accuracy-Analysis">
    <img src="PPRG Logo.png" alt="PPRG Logo">
  </a>

  <h3 align="center">CES Accuracy Analysis</h3>

  <p align="center">
    Accuracy of the Cooperative Election Study (2006–2024) under multiple weighting scenarios, with analysis in R and figures in Python.
    <br /><br />
    <a href="https://github.com/jdpru/CES-Accuracy-Analysis">View Repo</a>
  </p>
</div>




<!-- TABLE OF CONTENTS -->
<details open>
  <summary>Table of Contents</summary>
  <ol>
    <li><a href="#overview">Overview</a></li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#clone-the-repo">Clone the repo</a></li>
        <li><a href="#download-ces-data">Download CES data</a></li>
        <li><a href="#get-an-ipums-api-key">Get an IPUMS API Key</a></li>
        <li><a href="#open-the-ces-accuracy-analysisrproj-file">Open the CES Accuracy Analysis.Rproj file</a></li>
        <li><a href="#install-necessary-packages">Install Necessary Packages</a></li>
        <li><a href="#project-root">Project Root</a></li>
        <li><a href="#run">Run</a></li>
      </ul>
    </li>
    <li><a href="#building-the-paper">Building the Paper</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>




<!-- OVERVIEW -->
## Overview

This project calculated the accuracy of the Cooperative Election Study (CES) from 2006 to 2024 against election returns, Current Population Survey (CPS) demographics, turnout, and state populations. It did so under various weighting scenarios: unweighted, using the CES-provided weights, and using a custom set of weights generated with ANESRake according to marginal demographic distributions from the CPS.

After cloning the repo (instructions below), you will see a top-level directory with the following sub-directories: `code`, `data`, `tables_and_figures`, `sensitivity_analyses`, and `renv`. The paper itself is two LaTeX documents at the top level, `manuscript.tex` and `supplementary_material.tex`.

The pipeline has three stages, and the paper is built from their output:

1. **`code/analysisHQ.Rmd`** (R Markdown) does the recoding and analysis. It can be run straight through, and it writes five summary tables to `tables_and_figures/input_tables/`: `metrics_base.xlsx`, `most_specific.xlsx`, `national_errors.xlsx`, `national_sample_size.xlsx`, and `vars_used_by_anesrake.xlsx`.
2. **`tables_and_figures/figuresHQ.ipynb`** (Python, Jupyter) reads `input_tables/` and builds every table, figure, and in-text number the paper uses. Its cells follow the paper's order, and its headings use the paper's table and figure numbers. Output goes to `tables_and_figures/output/`:
   - `output/main/`: tables and figures loaded by `manuscript.tex`.
   - `output/supplementary/`: tables and figures loaded by `supplementary_material.tex`.
   - `output/prose_numbers.tex`: LaTeX macros for the numbers quoted in the text. Both documents load it.
3. **`sensitivity_analyses/`** (Python) reruns `figuresHQ.ipynb` with groups of contests removed, for Supplementary Material section H. It writes `output/sensitivity_numbers.tex` and `output/supplementary/TableS11_sensitivity_exclusions.tex`. It has its own README.

Every hand correction to the election-return and skip files is listed cell by cell in `data/corrections_log/`. The state-legislative write-in votes added on Dec 6, 2026 are documented in `data/misc./writein_full_pass/`, with every source line, the netting against write-ins already in the returns, and the scripts that made the change.

`tables_and_figures/` also holds `table_align.py`, which lines up the decimal points in the numeric columns of the LaTeX tables. `figuresHQ.ipynb` and `sensitivity_analyses/make_paper_outputs.py` import it, so it must stay in that folder. It also holds two folders:

- **`process_diagram/`** holds `Figure1_process_diagram.pdf` (Figure 1, the CES sampling and weighting schematic) and the source to rebuild it. It has its own README.
- **`guide_evidence/`** holds `evidence01.png` through `evidence12.png`, screenshots from CES guides used in the Supplementary Material.

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- GETTING STARTED -->
## Getting Started

### Clone the repo
1. Clone the repo
   ```sh
   git clone https://github.com/jdpru/CES-Accuracy-Analysis.git
   ```
### Download CES data
2. CES data should be downloaded from the CES Dataverse. The Dataverse can be accessed [directly](https://dataverse.harvard.edu/dataverse/cces), though the search can be finicky. [Tufts CES data downloads](https://tischcollege.tufts.edu/research-faculty/research-centers/cooperative-election-study/data-downloads-and-tools-scholars) (under "Download CES Datasets and Documentation") link to each year's release.
3. Each year's file should be placed in `data/CES Data/`. `data/download_ces_data.sh` fetches the nine files for 2006–2022 from Dataverse and checks each against a pinned MD5. The 2024 file must be downloaded by hand and saved under the name given in `data/README.md`. The CES occasionally releases updates, so just ensure that the name of each file matches whatever is being loaded in the "CES Datasets" chunk of analysisHQ.Rmd.


### Get an IPUMS API Key
4. I use the IPUMS API to download the relevant CPS data. A free key can be acquired at [https://developer.ipums.org/docs/v2/get-started/](https://developer.ipums.org/docs/v2/get-started/).
5. Save the key once with `ipumsr::set_ipums_api_key("your key", save = TRUE)`, which stores it as `IPUMS_API_KEY` in your `~/.Renviron`, then restart R. analysisHQ.Rmd reads it from there; do not paste it into the Rmd. The first run downloads the CPS extracts into `data/IPUMS CPS Artifacts/`, and later runs read those files. CPS data can also be [downloaded manually from IPUMS](https://cps.ipums.org/cps-action/variables/group) if preferred.

### Open the CES Accuracy Analysis.Rproj file
6. Opening the project activates [renv](https://rstudio.github.io/renv/), and `renv::restore()` installs the package versions recorded in `renv.lock`. See the renv docs if you run into environment issues.

### Install necessary packages
7. The first chunk of analysisHQ.Rmd installs any required package that is missing, from CRAN:
```r
if (any(pckgs %notin% rownames(installed.packages())==TRUE)){
install.packages(pckgs, repos = c(CRAN = "http://cloud.r-project.org"))}
```

### Project Root
8. The setup chunk of **analysisHQ.Rmd** finds the project root with the [here](https://here.r-lib.org/) package, from the `.here` file at the top of the repo, so the paths resolve from any working directory and nothing needs to be set.

### Run
Once the environment is set up, run the pipeline in this order:

9. **`analysisHQ.Rmd`** (in `code/`) can be run from top to bottom. It writes five tables to `tables_and_figures/input_tables/`.

10. **`figuresHQ.ipynb`** (in `tables_and_figures/`) can then be run from top to bottom. It needs Python 3.13 with the packages pinned in `requirements.txt`, which `pip install -r requirements.txt` installs. It reads from `input_tables/`, which the repo ships with the tables from the final run, so it can be run without first running analysisHQ.Rmd. It writes the paper's tables, figures, and in-text number macros to `tables_and_figures/output/` (`main/`, `supplementary/`, and `prose_numbers.tex`). Running it creates the `output/` subfolders. `output/` is git-ignored, so it will not appear in a fresh clone.

11. **`sensitivity_analyses/`**: from that folder, run `python3 build_flags.py && python3 run_variants.py && python3 compare.py && python3 make_paper_outputs.py`. This needs the same Python environment as step 10 and writes the numbers and table for Supplementary Material section H to `tables_and_figures/output/`.

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- BUILDING THE PAPER -->
## Building the Paper

The paper is `manuscript.tex` and `supplementary_material.tex`, both at the repo root. They cross-reference each other with the `xr-hyper` package, so each needs the other's `.aux` file. The `latexmkrc` at the root makes `latexmk` build the other document first, so build with `latexmk`. The bibliography is `CESBib.bib` (biblatex).

To compile (for example on Overleaf), the project root needs:

- `manuscript.tex`
- `supplementary_material.tex`
- `CESBib.bib`
- `latexmkrc`
- `output/prose_numbers.tex`
- `output/sensitivity_numbers.tex`
- `output/main/`
- `output/supplementary/`
- `process_diagram/Figure1_process_diagram.pdf`
- `guide_evidence/`

In the repo, `output/`, `process_diagram/`, and `guide_evidence/` live under `tables_and_figures/`. Copy them to the root of the compile directory.

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- LICENSE -->
## License

Distributed under the MIT License. See `LICENSE` for more information.

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- CONTACT -->
## Contact

Jefferson (JD) Pruett - [https://www.linkedin.com/in/jd-pruett-4033b8194/](https://www.linkedin.com/in/jd-pruett-4033b8194/)

Project Link: [https://github.com/jdpru/CES-Accuracy-Analysis](https://github.com/jdpru/CES-Accuracy-Analysis)

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- ACKNOWLEDGMENTS -->
## Acknowledgments

Thank you Jon Krosnick for advising on this project. 

Ballotpedia provided a large portion of the state-level election data. 

IPUMS harmonized CPS datasets were used. 
Sarah Flood, Miriam King, Renae Rodgers, Steven Ruggles, J. Robert Warren, Daniel Backman, Etienne Breton, Grace Cooper, Julia A. Rivera Drew, Stephanie Richards, David Van Riper, and Kari C.W. Williams. IPUMS CPS: Version 13.0 [dataset]. Minneapolis, MN: IPUMS, 2025. https://doi.org/10.18128/D030.V13.0 (2006–2022)

Sarah Flood, Miriam King, Renae Rodgers, Steven Ruggles, J. Robert Warren, Daniel Backman, Etienne Breton, Grace Cooper, Julia A. Rivera Drew, Stephanie Richards, David Van Riper, and Kari C.W. Williams. IPUMS CPS: Version 14.0 [dataset]. Minneapolis, MN: IPUMS, 2026. https://doi.org/10.18128/D030.V14.0 (2024)


<p align="right">(<a href="#readme-top">back to top</a>)</p>

