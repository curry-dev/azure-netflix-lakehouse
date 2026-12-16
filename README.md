# Azure Netflix Lakehouse

![Azure](https://img.shields.io/badge/Azure-0078D4) ![Databricks](https://img.shields.io/badge/Databricks-FF3621?logo=databricks&logoColor=white) ![PySpark](https://img.shields.io/badge/PySpark-E25A1C?logo=apachespark&logoColor=white) ![Delta Lake](https://img.shields.io/badge/Delta_Lake-00ADD8)

I built this project to explore how Azure Data Factory and Databricks work together in a lakehouse. I used Auto Loader to pick up new files, PySpark to clean the titles data, and Delta Live Tables (DLT) to apply quality rules in Gold.

## How it works

```mermaid
flowchart TD
    A[GitHub CSV files] --> B[ADF Copy activity]
    B --> C[ADLS Raw]
    C --> D[Auto Loader]
    D --> E[Bronze Delta]
    E --> F[PySpark Silver titles]
    B --> G[Bronze lookup CSVs]
    G --> H[Parameterized lookup notebook]
    H --> I[Silver lookup Delta]
    F --> J[DLT Gold tables]
    I --> J
    J -. future serving .-> K[Synapse / Power BI]
```

I separated ingestion from transformations so new files can land without rerunning the whole ingestion history. Auto Loader keeps its own checkpoint and schema metadata. For the small Silver dataset, I use a full refresh; Gold reads those snapshots rather than streaming from tables that are overwritten.

## Data

The included `data/netflix_titles.csv` has 6,236 rows and nine columns, including title, type, release year, rating, duration and show ID. Four optional lookup files (cast, directors, countries and category) are needed for the lookup branch and are not included. The titles-only path works independently once Azure resources are configured.

## ADF and Databricks workflows

![ADF pipeline](screenshots/adf-pipeline.png)

The ADF pipeline gets GitHub file metadata, sets an array variable, validates the source and copies files in a ForEach activity.

![Copy activity](screenshots/adf-copy.png)

![Lookup workflow](screenshots/lookup-workflow.png)

I pass the lookup folder list through Databricks task values so a ForEach task can reuse the same notebook. A separate conditional workflow demonstrates running the titles transformation on Sunday.

![Conditional workflow](screenshots/conditional-workflow.png)

## Storage layout

![Azure resources](screenshots/azure-resources.png)

![Bronze storage](screenshots/bronze-storage.png)

![Silver storage](screenshots/silver-storage.png)

## Running the project

See [setup instructions](docs/setup.md) for Azure resources, notebook parameters and job dependencies. The notebooks are a portable reconstruction of the pipeline and have not been rerun in a new workspace. ADF and job screenshots show the configuration; deployable exports are not included.

## What I would improve next

- Define explicit schemas and quarantine invalid records instead of relying on inference.
- Resolve duplicate or missing show IDs before introducing key-based Silver MERGE operations.
- Preserve full rating labels rather than splitting at hyphens.
- Replace global duration ranking with a partitioned ranking if the dataset grows.
- Add a serving model in Synapse and Power BI; these are not implemented here.

## Reference

[Azure Netflix project tutorial](https://www.youtube.com/watch?v=uc-u_juRg-w&t=900s)
