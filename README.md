
# Southwestern France Wildfires

**Advanced Data Analytics — 2026**  
HEC Lausanne, University of Lausanne  
Author: Mathieu Lilli

<table align="center" width="70%">
  <tr>
    <td align="right">
      <img src="assets/wildfire_banner.jpg" width="100%" alt="Wildfire landscape">
      <br>
      <sub>© Maximilien Lamy</sub>
    </td>
  </tr>
</table>

## Research Question

> **Is it possible to predict the final burned area of a warm-season wildfire in southwestern France, using pre-fire weather, hydrological conditions and road network density?**

## Research Paper

[Read the full research paper (PDF)](Southwestern_France_Wildfires_Report.pdf)

## Presentation Video

[Watch the project presentation (15 minutes)](https://1drv.ms/v/c/f31ef07a8e3da47c/IQBeVt1fi_L4S6Ok4mIOSjaXAZX5-G77bOxzIzJQyWP-Wbg?e=awF3aQ)

## Project Overview

This project investigates the relationship between environmental conditions and final wildfire burned areas in southwestern France (Nouvelle-Aquitaine and Occitanie) over the period 2016–2026.

The analysis combines wildfire observations with meteorological, hydrological and road network data to assess the extent to which conditions preceding wildfire ignition can explain final burned areas.

The project combines exploratory data analysis, supervised machine learning, unsupervised learning and interactive visualization tools.

## Repository Structure

| File | Description |
|---|---|
| [01_get_effis_and_weather_data.ipynb](01_get_effis_and_weather_data.ipynb) | Wildfire data collection and integration of meteorological and hydrological variables. |
| [02_add_road_density_to_dataset.ipynb](02_add_road_density_to_dataset.ipynb) | Integration of road network data and computation of road density within 5 km of wildfire centroids. |
| [03_data_explo_and_cleaning.ipynb](03_data_explo_and_cleaning.ipynb) | Exploratory data analysis, data cleaning, feature selection and construction of the warm-season dataset. |
| [04_model.ipynb](04_model.ipynb) | Predictive modelling, grouped cross-validation, hyperparameter tuning and model evaluation. |
| [05_interractive_tool.ipynb](05_interractive_tool.ipynb) | Interactive geographical exploration of wildfires and their characteristics. |
| [06_complementary_exploratory_analysis.ipynb](06_complementary_exploratory_analysis.ipynb) | Complementary analysis of burned area distributions, concentration and explanatory variables. |
| [07_Takeaway_app_comparison_colab_v6.ipynb](07_Takeaway_app_comparison_colab_v6.ipynb) | Wildfire Twins: an interactive comparison of extreme wildfires and smaller wildfires occurring under similar conditions. |
| [08_K_mean.ipynb](08_K_mean.ipynb) | K-means clustering, Principal Component Analysis and interactive exploration of wildfire regimes. |
| [utils.py](utils.py) | Shared functions for dataset retrieval and file management. |
| [requirements.txt](requirements.txt) | Python dependencies required to execute the notebooks. |
| [data/processed/](data/processed/) | Intermediate and final datasets generated throughout the project. |

## Data Sources

The project relies primarily on the following data sources:

- **European Forest Fire Information System (EFFIS):** wildfire burned areas, dates and geographical information provided by the Copernicus Emergency Management Service.  
  [EFFIS — Data and Services](https://forest-fire.emergency.copernicus.eu/applications/data-and-services)

- **Open-Meteo Historical Weather API:** historical meteorological and hydrological variables extracted using ERA5-Seamless reanalysis data for the seven days preceding each wildfire.  
  [Open-Meteo — Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api)

- **OpenStreetMap / Geofabrik:** regional road network data used to compute road length and road density around wildfire centroids.  
  [Geofabrik — France regional extracts](https://download.geofabrik.de/europe/france.html)  
  [OpenStreetMap — Copyright and licence](https://www.openstreetmap.org/copyright)

- **France GeoJSON:** geographical boundaries of French departments used in the exploratory analysis.  
  [France GeoJSON](https://github.com/gregoiredavid/france-geojson)

### Original Data

Due to their size, the original geographical datasets are distributed through GitHub Releases:

- [EFFIS Burnt Areas — Original Dataset](../../releases/tag/effis-data-v1)
- [OpenStreetMap — Original Geofabrik Data](../../releases/tag/osm-data-v1)

Source information and licensing details are provided in the corresponding release descriptions.

© OpenStreetMap contributors.

### Processed Data

The following datasets are available in `data/processed/`:

| Dataset | Description |
|---|---|
| `effis_weather_southwest.csv` | Wildfire observations combined with meteorological and hydrological data. |
| `effis_weather_roads_southwest.csv` | Dataset enriched with road network variables. |
| `effis_model_ready.csv` | Cleaned dataset prepared for statistical analysis. |
| `effis_model_ready_warm_season.csv` | Final dataset restricted to wildfires occurring between May and September. |

The final warm-season dataset contains 411 wildfire observations. Nine explanatory variables are selected for predictive modelling and clustering.

## Methodology

The main analytical approaches implemented in this project are:

- Exploratory data analysis and feature selection.
- Logarithmic transformation of the burned area target.
- Grouped train/test splitting and cross-validation based on calendar weeks.
- Dummy Regressor, Ridge Regression, Random Forest and XGBoost.
- Hyperparameter tuning and predictive performance evaluation.
- Analysis of burned area concentration using the Lorenz curve and Gini coefficient.
- Similarity analysis based on explanatory variable percentile ranks.
- K-means clustering and three-dimensional PCA visualization.

## Reproducing the Analysis

### 1. Clone the repository

```bash
git clone https://github.com/mathieulilli-ops/Southwestern-France-Wildfires.git
cd Southwestern-France-Wildfires
```

### 2. Install the required Python packages

```bash
python -m pip install -r requirements.txt
```

### 3. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open the desired notebook, restart its kernel and execute all cells sequentially from top to bottom.

The working directory must be the repository root so that the shared utility module and relative dataset paths can be resolved correctly.

### Execution Options

**Full data preparation and analysis**

Execute notebooks 01 to 08 in numerical order.

The original geographical datasets are automatically downloaded and extracted when required. Note that downloading and processing the geographical data may take a considerable amount of time and requires several gigabytes of available disk space.

Notebook 01 uses the published weather dataset by default to avoid repeating the historical weather API requests. To retrieve all weather observations from scratch, set `USE_PUBLISHED_WEATHER_DATA = False` and move the existing `effis_weather_southwest.csv` file out of the processed data directory before execution.

**Direct analysis using the processed datasets**

Notebooks 04 to 08 can be executed independently using the processed datasets already provided in the repository, without repeating the original data collection and preparation stages.

### Running the Notebooks in Google Colab

The notebooks can also be executed in Google Colab.

Before executing a notebook, run the following commands in a temporary setup cell within the same Colab session:

```python
!git clone https://github.com/mathieulilli-ops/Southwestern-France-Wildfires.git
%cd /content/Southwestern-France-Wildfires
!pip install -r requirements.txt
```

Then execute the notebook cells sequentially.

No access to the author's personal Google Drive is required.

Interactive visualizations should be explored in a running notebook environment rather than exclusively through GitHub's static notebook preview.

### Running the Notebooks in Nuvolos

The project was tested in the Nuvolos environment provided for the
Advanced Data Analytics course, using Python 3.12 and an isolated
Python virtual environment.

Open a terminal in Nuvolos and execute:

```bash
cd /files
git clone https://github.com/mathieulilli-ops/Southwestern-France-Wildfires.git
cd Southwestern-France-Wildfires

python -m venv /tmp/wildfire-test-env

/tmp/wildfire-test-env/bin/python -m pip install -r requirements.txt

/tmp/wildfire-test-env/bin/python -m ipykernel install --user \
    --name wildfire-test \
    --display-name "Python (Wildfire test)"
```

If the repository has already been cloned, skip the cloning step.

Open the desired notebook in JupyterLab and select the
**Python (Wildfire test)** kernel.

If the notebook's working directory is not the repository root,
execute the following command in a temporary setup cell:

```python
%cd /files/Southwestern-France-Wildfires
```

Then execute all original notebook cells.

The interactive applications in notebooks 07 and 08 have been
adapted to support both Google Colab and JupyterLab.

### Computational Requirements and Execution Time

The project can be executed using the standard Nuvolos workspace
provided by the course. No additional paid computing resources,
specialized hardware or GPU are required for the tested workflow.

Internet access and several gigabytes of free disk space are
required when downloading and extracting the original geographical
datasets.

Approximate execution times:

| Stage | Estimated running time |
|---|---|
| Environment setup and package installation | 1–5 minutes |
| Notebook 01 using the published weather dataset | Less than 1 minute, excluding initial downloads |
| Notebook 02 including geographical data processing | Approximately 5 minutes |
| Notebook 03 | Approximately 1 minute |
| Notebooks 04–08 | Generally a few minutes in total |
| Complete workflow using the published weather dataset | Approximately 10–20 minutes |

These estimates depend on the available computational resources,
internet connection and whether the required files have already
been downloaded. Retrieving all historical weather observations
from the API may take considerably longer.

### Reproducibility Validation

All eight notebooks were executed in an isolated Python
environment on Nuvolos, independently of Google Colab.

The following dataset dimensions were reproduced:

- Dataset enriched with road network variables: 4,991 observations
  and 20 columns, with no missing values.
- Final warm-season dataset: 411 observations and 21 columns,
  with no missing values.

The predictive modelling results were essentially identical to
those obtained in Google Colab, with a negligible numerical
difference in the initial Random Forest MAE.

The reproducibility test used the published meteorological dataset
rather than repeating the complete historical weather API
collection process.

## Main Findings

The supervised learning models highlight the difficulty of accurately predicting final burned areas using the selected explanatory variables alone.

Complementary exploratory analysis reveals a strong concentration of total burned area among a small proportion of extreme wildfires.

The K-means analysis identifies two contrasting wildfire regimes, with larger wildfires predominantly associated with warmer, drier and windier environmental conditions.

These findings highlight potentially relevant indicators for wildfire monitoring and prevention, while remaining subject to the limitations of the available data.

## Code Attribution and Use of Generative AI

ChatGPT was used as a coding assistant during the development of this project, notably for implementation, debugging, code organization, visualization and reproducibility.

The respective contributions of Mathieu Lilli and ChatGPT are documented in the code attribution comments throughout the notebooks.
