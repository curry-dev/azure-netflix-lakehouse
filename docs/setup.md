# Setup

1. Create an Azure resource group, ADLS Gen2 account and raw, bronze, silver, gold and metastore containers. Create ADF and an Azure Databricks workspace.
2. Create a Databricks access connector with managed identity and grant the required Storage Blob Data Contributor access at the appropriate scope. Configure Unity Catalog metastore, catalog, storage credential and external locations. Grant the job identity access to the locations.
3. In ADF create HTTP/GitHub and ADLS linked services and parameterized datasets. Use a Web activity to list source files, Set Variable to store the file array, Validation where appropriate, and ForEach with Copy activity. Land titles under `raw/netflix_titles/`. Alternatively upload the included CSV directly for a local source test. If available, copy lookup CSVs to `bronze/<lookup_name>/`.
4. Import notebooks into Databricks. Set `storage_account` on notebooks 01, 02 and 04. Run 01 after ingestion, then 04. The AvailableNow trigger processes available new files and terminates. Keep checkpoint and schema paths stable across runs.
5. Optional lookup job: run 03 as `lookup_locations`, then configure a ForEach task with inputs `{{tasks.lookup_locations.values.my_arr}}`. Pass `{{input.sourcefolder}}` and `{{input.targetfolder}}` to notebook 02. Skip this job unless all four lookup files are available.
6. Optional schedule demonstration: run 05 as `WeekdayLookup`, configure an If/else task comparing `{{tasks.WeekdayLookup.values.weekoutput}}` to `7`. Run 04 on the true branch and 06 on the false branch. Use UTC for the weekday calculation or explicitly adapt it to your schedule timezone.
7. Create a Lakeflow Declarative Pipelines (formerly DLT) pipeline using 07 as source. Set pipeline configuration `project.storage_account` to the account name and choose the target catalog and schema. Set `project.include_lookups=true` only after the lookup job succeeds. Run after Silver completes. Gold uses batch reads because Silver overwrites its snapshots.
8. Check counts and null/duplicate show IDs before publishing. The expectations drop null show IDs, but do not enforce uniqueness. Synapse and Power BI are future serving options.

The ADF and workflow configurations are manual setup instructions, not exported deployment definitions. No cloud execution has been performed on this version.
