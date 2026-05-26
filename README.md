# Inventory & Reorder Intelligence Pipeline

## Overview
This project builds an end-to-end inventory intelligence system that transforms raw Excel operational data into a structured warehouse-style analytics model.

It produces two core outputs:
- **Inventory Value Analytics** → Identifies where working capital is concentrated and how inventory value is distributed across SKUs and locations
- **Reorder Intelligence System** → Ranks SKU-location combinations based on depletion behavior, usage patterns, and inventory pressure

The system is designed to support:
- warehouse planning
- purchasing prioritization
- inventory risk visibility
- working capital analysis

This is a **decision-support system**, not an automated purchasing tool.

## Quick Start

### 1. Clone the repository

```bash
git clone <repo-url>
cd inventory-analytics-pipeline
```

### 2. Run pipeline

Option A (recommended on Windows):

```text
Double click run.bat
```

This will:
- create a virtual environment
- install dependencies
- run the full pipeline
- automatically open Jupyter in browser window

Option B (manual execution):
```bash
pip install -r requirements.txt
python pipelines/run_full_pipeline.py
python jupyter lab notebooks
```

### 3. Open analysis notebooks
After the pipeline completes:

- `notebooks/inventory_value_analysis.ipynb`
- `notebooks/reorder_analysis.ipynb`

> Important: notebooks depend on pipeline outputs. Run pipeline first.

## Included Sample Data
This repository includes sanitized sample source files required to run the full pipeline end-to-end. No proprietary or sensitive operational data is included.

## Example Pipeline Outputs

### **1. Inventory Value Analysis**

#### Top SKU Concentration by Location
This visualization shows the most dominant SKU in each location and measures its share of total inventory value to identify if locations are overly dependent on a single SKU.

![Top SKU Concentration by Location Bar Graph](docs/images/top_sku_concentration.png)

### **2. Reorder Intelligence System**

#### Top Reorder Candidates
This visualization highlights the highest-priority SKU-location combinations based on a composite scoring framework consisting of:
- sustained inventory depletion
- elevated usage behavior
- limited inventory coverage
- stable historical demand patterns

The objective is to inform purchasing decisions.

![Top Reorder Candidates Bar Graph](docs/images/top_reorder_candidates.png)

#### Reorder Candidate Positioning
This visualization compares:
- inventory coverage
- rolling usage behavior
- reorder classification

The objective is to inspect whether high-priority candidates occupy reasonable operational positions within the inventory landscape.

![Reorder Candidate Positioning Scatter plot](docs/images/reorder_candidate_positioning.png)

## Core Features

- End-to-end Excel → warehouse-style analytics pipeline
- Snapshot-based inventory fact modeling
- Star-schema dimensional structure
- Reorder signal generation using behavioral inventory metrics
- Automated pipeline execution scripts
- Validation layers across ingestion, staging, dimensions, and facts
- Inventory value concentration analysis
- Visual operational diagnostics and prioritization outputs

## System Architecture

### Data Flow
The pipeline follows a layered warehouse-style architecture:

```text
Source Excel Files
        ↓
Raw Layer (standardized ingestion)
        ↓
Staging Layer (cleaned + normalized structure)
        ↓
Dimension Tables (item, location, date)
        ↓
Fact Tables
   ├── fact_inventory_snapshot
   └── fact_purchases
        ↓
Analytics Layer (notebooks)
   ├── inventory_value_analysis.ipynb
   └── reorder_analysis.ipynb
        ↓
Insights & Outputs
```

## Design Principles
1. **Snapshot-based inventory model**  
Inventory represents periodic state, not transactions.
2. **Separation of concerns**
- facts → canonical data model
- staging → cleaned transformations
- notebooks → interpretation layer
3. **Decision-support focus**  
Outputs support human purchasing decisions, not automation.

## Repository Structure

```text
data/
├── raw/
├── reference/
├── source_files/
├── staged/
├── marts/
│   ├── dimensions/
│   └── facts/

notebooks/
├── inventory_value_analysis.ipynb
└── reorder_analysis.ipynb

pipelines/
├── run_ingestion.py
├── run_staging.py
├── run_dimensions.py
├── run_facts.py
└── run_full_pipeline.py

src/
├── ingestion/
├── staging/
├── config/
├── dimensions/
├── facts/
├── analysis/
├── validation/
└── utils/

tests/
```

## Data Model

### Dimension Tables
**dim_item**  
- item_key, sku, description, uom

**dim_location**  
- location_key, region, department

**dim_date**  
- date_key, snapshot_date, year_month, quarter

### Fact Tables
**fact_inventory_snapshot**  
- inventory state at snapshot time
- quantity, unit cost, inventory value

**fact_purchases**  
- procurement events
- ordered quantities and costs

## Analytics Modules

### 1. Inventory Value Analysis
Located in: `notebooks/inventory_value_analysis.ipynb`

#### **Key Insights:**
- Inventory value is highly concentrated (Pareto distribution)
- Value is driven by both volume and unit cost
- Certain regions hold disproportionate working capital
- SKU-level dominance exists within warehouses
- Unit cost data quality is a key constraint

#### Purpose:
Understand **capital exposure and structural inventory risk**

### 2. Reorder Intelligence System
Located in:
`notebooks/reorder_analysis.ipynb`

#### Pipeline stages:
1. Monthly alignment of inventory + purchases
2. Inventory depletion estimation
3. Behavioral signal extraction (rolling usage, volatility)
4. Signal quality filtering
5. Composite scoring model
6. Ranked reorder candidate generation (latest snapshot only)

#### Output:
- ranked SKU-location reorder candidates
- priority classification (e.g. CRITICAL, HIGH, MEDIUM, LOW)
- supporting metrics:
    - coverage_months
    - usage_cv
    - rolling usage estimates

#### **Key insights:**
- Reorder pressure is concentrated in a small subset of SKU-location pairs
- Signal filtering significantly improves stability
- Purchase frequency alone is not a reliable proxy for demand
- Warehouse structure strongly influences reorder behavior

## Pipeline Architecture

### End-to-end pipeline scripts:
```text
pipelines/
├── run_ingestion.py
├── run_staging.py
├── run_dimensions.py
├── run_facts.py
└── run_full_pipeline.py
```

### Execution order:
1. Ingest raw Excel files
2. Standardize staging layer
3. Build dimension tables
4. Build fact tables
5. Generate analytics-ready datasets
```bash
python pipelines/run_full_pipeline.py
```

## Key Design Decisions

### 1. Snapshot-based inventory model
Inventory is not transactional, it's periodic state capture.

### 2. Separation of concerns
- facts = standardized truth layer
- views = analytical transformations
- notebooks = interpretation layer

### 3. Reorder scoring philosophy
The model prioritizes:
- sustained usage over spikes
- stability over noise
- inventory pressure over purchase frequency

### 4. Output is decision support, not automation
This system informs purchasing decisions, it does not execute them.

## Data Quality Notes
Known constraints:
- Missing unit cost values affect inventory valuation accuracy
- Inventory transfers are not tracked
- External procurement channels are not included

## Pipeline Execution

### Full pipeline:
```bash
python pipelines/run_full_pipeline.py
```

### Step-by-step execution:
```bash
python pipelines/run_ingestion.py
python pipelines/run_staging.py
python pipelines/run_dimensions.py
python pipelines/run_facts.py
```

### Run analysis:
- Open notebooks/
- Execute:
    - inventory_value_analysis.ipynb
    - reorder_analysis.ipynb

## Outputs

### Inventory Value Analysis produces:
- SKU concentration profiles
- regional capital distribution
- cost vs quantity decomposition
- value trend diagnostics

### Reorder Analysis produces:
- ranked SKU-location reorder candidates
- priority tiers (CRITICAL → LOW)
- depletion and usage metrics
- operational reorder signals

## Intended Use
This system supports:
- inventory planning teams
- purchasing prioritization
- warehouse operations review
- financial exposure monitoring

This is not intended to be used as a forecasting system. It is a **behavioral signal and prioritization engine.**

## Validation & Testing
Validation layers are included throughout the pipeline to ensure:
- schema consistency
- key integrity
- dimensional linkage quality
- fact-table completeness
- staging quality checks

Test coverage includes:
- ingestion validation
- staging validation
- dimension validation
- fact validation

## Technologies Used
- Python
- pandas
- numpy
- pyarrow (parquet)
- openpyxl
- matplotlib
- Jupyter notebooks
- pytest

## Future Improvements
Potential future enhancements include:
- lead time integration
- transactional inventory movement tracking
- safety stock calculations
- automated scheduling / orchestration
- dashboard integration