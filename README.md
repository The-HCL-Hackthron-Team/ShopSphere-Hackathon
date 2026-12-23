# AWS Glue Pipeline

A hands-on AWS Cloud and Data Engineering practice project exploring how
to store raw data in Amazon S3, discover its structure with AWS Glue
Crawlers, maintain metadata in the AWS Glue Data Catalog, and prepare
data for transformation and analytics.

> **Project scope:** This repository documents the AWS services, setup,
> workflow, and practical exercises covered in the accompanying project
> report. The report shows an S3 CSV upload, AWS Glue console setup, IAM
> role creation, and Data Catalog configuration. It does not include
> evidence of a completed Glue ETL job run or a verified Redshift load,
> so those steps are described as the intended workflow rather than a
> confirmed deployment.

## Project overview

The project follows a basic data-engineering workflow:

1.  Prepare structured source data in CSV format.
2.  Upload the raw CSV file to an Amazon S3 bucket.
3.  Configure IAM permissions so AWS Glue can access the required
    resources.
4.  Create an AWS Glue Crawler to inspect the source data and infer its
    schema.
5.  Store discovered metadata in the AWS Glue Data Catalog.
6.  Use AWS Glue ETL / Visual ETL concepts to select, rename, clean, and
    transform columns.
7.  Store transformed output in a curated S3 location, with Parquet and
    Snappy compression as the target format.
8.  Explore how curated data can be queried for analytics, including the
    Redshift integration workflow.

## Architecture

``` text
CSV source data
      |
      v
Amazon S3 (raw)
      |
      v
AWS Glue Crawler
      |
      v
AWS Glue Data Catalog
      |
      v
AWS Glue ETL / Visual ETL
      |
      v
Amazon S3 (curated - Parquet/Snappy)
      |
      v
Amazon Redshift (analytics integration)
```

IAM roles and policies provide the permissions required for the services
to interact.

## AWS services and technologies

  -----------------------------------------------------------------------
  Service / technology                Role in the project
  ----------------------------------- -----------------------------------
  Amazon S3                           Stores source CSV files and the
                                      planned curated output

  AWS Glue Crawler                    Discovers source schema and creates
                                      or updates catalog metadata

  AWS Glue Data Catalog               Stores database, table, and schema
                                      metadata

  AWS Glue ETL / Visual ETL           Provides the data transformation
                                      workflow

  AWS IAM                             Controls access through users,
                                      roles, and permissions

  Amazon Redshift                     Explored as an analytics
                                      destination for data stored in S3

  SQL                                 Used for querying and analysing
                                      relational datasets

  Linux                               Used for basic file management and
                                      system-monitoring practice
  -----------------------------------------------------------------------

## Repository structure

``` text
aws_glue_pipeline/
├── README.md
├── data/
│   └── people.csv                 # Add a sample, non-sensitive CSV dataset
├── scripts/
│   └── employee_etl.py            # Add the Glue ETL script when available
├── architecture/
│   └── architecture.png           # Add the workflow diagram
└── screenshots/
    ├── s3-upload.png
    ├── glue-crawler.png
    ├── iam-role.png
    └── data-catalog.png
```

The folders and filenames above are a suggested repository layout. Add
only files that are actually present in the repository.

## Setup and workflow

### 1. Prepare the source data

Use a small CSV dataset with column headers. The practical report
includes a `people.csv` file uploaded to Amazon S3. Do not upload
personal, confidential, or production data to a public repository.

### 2. Create an S3 bucket and upload the CSV

-   Open the Amazon S3 console.
-   Create or select a bucket in your chosen AWS Region.
-   Create a folder/prefix for raw input data, such as `raw/`.
-   Upload the CSV file.

Example S3 layout:

``` text
s3://<your-bucket>/
└── raw/
    └── people.csv
```

### 3. Configure IAM permissions

Create or select an IAM role for AWS Glue and grant only the permissions
needed for the job, crawler, and relevant S3 locations. Avoid sharing
access keys, account IDs, ARNs containing personal identifiers, or
credentials in this repository.

### 4. Configure the Glue Data Catalog and Crawler

-   Open AWS Glue.
-   Create a database in the Data Catalog.
-   Create a crawler with the S3 raw-data location as its source.
-   Choose the appropriate IAM role.
-   Run the crawler.
-   Check the resulting table and inferred columns in the Data Catalog.

### 5. Define the ETL transformation

Use AWS Glue Studio / Visual ETL or a Glue PySpark script to apply the
transformations required by the dataset. The practical workflow covers
operations such as selecting and renaming columns, changing data types,
removing null values, and cleaning records.

### 6. Write curated output

The target workflow stores transformed data in a separate S3 prefix, for
example:

``` text
s3://<your-bucket>/
├── raw/
│   └── people.csv
└── curated/
    └── <transformed-output>
```

The report identifies Parquet format with Snappy compression as the
intended curated-output format. Confirm the job configuration and output
files in your own AWS account before describing the pipeline as
successfully executed.

### 7. Analytics integration

The report also explores loading data from S3 into Amazon Redshift and
running SQL queries. Treat this as an integration/learning component
unless you have verified a successful load in your environment.

## Additional SQL and Linux practice

The practical report also contains SQL exercises using employee,
department, customer, project, and transaction datasets. Topics include:

-   Department-wise average and highest salaries.
-   Top three highest-paid employees per department using ranking.
-   Total customer spending and monthly transaction counts.
-   Customers with no transactions.
-   Department-wise employee counts.
-   Employees associated with multiple projects.
-   Customer revenue percentage and projects above average budget.

Linux practice covers basic commands for identity, navigation, listing
files, creating directories and files, viewing file contents, checking
disk usage, memory, uptime, and appending text to files.

These exercises are supplementary practice and are separate from the
S3-to-Glue pipeline.

## Evidence and screenshots

Add screenshots that demonstrate the actual state of your AWS resources,
such as:

-   CSV file uploaded to S3.
-   Glue crawler configuration and successful crawler run.
-   Database and table visible in the Glue Data Catalog.
-   Glue ETL job configuration and successful run.
-   Processed output files visible in the curated S3 prefix.
-   Redshift query results, if that integration has been completed.

The accompanying report currently documents the S3 upload, Glue console,
IAM role, and Data Catalog setup. Capture fresh screenshots of
successful crawler and ETL runs if you complete those steps.

## Security and cost notes

-   Never commit AWS access keys, secret keys, passwords, session
    tokens, or private account details.
-   Keep S3 buckets private unless public access is explicitly required
    and safely configured.
-   Use least-privilege IAM permissions.
-   Remove unused AWS resources after practice to avoid unexpected
    charges.
-   Check current AWS pricing before creating Glue jobs, Redshift
    clusters, or other billable resources.

## Learning outcomes

This project provides practical exposure to:

-   Object storage with Amazon S3.
-   Schema discovery and metadata management with AWS Glue.
-   IAM roles and service permissions.
-   ETL concepts and data-cleaning operations.
-   Columnar storage concepts using Parquet and Snappy.
-   SQL-based data analysis.
-   Basic Linux commands and system monitoring.

## Author

**Naveen Kumar S.**

AWS Cloud & Data Engineering practice project.
