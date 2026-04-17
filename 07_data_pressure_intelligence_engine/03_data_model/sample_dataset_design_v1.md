# Sample Dataset Design v1

## Goal
Create a synthetic dataset that simulates data pressure across workflows, assets, owners, and storage conditions.

## Initial tables or files

### 1. data_assets.csv
Columns:
- asset_id
- asset_name
- asset_type
- owner_team
- storage_location
- retention_state
- estimated_size_gb
- sensitivity_level

### 2. workflows.csv
Columns:
- workflow_id
- workflow_name
- owner_team
- ai_related
- frequency_per_day
- source_asset_id
- output_asset_id

### 3. storage_locations.csv
Columns:
- location_id
- location_name
- location_type
- monthly_cost_estimate
- region
- archive_supported

### 4. pressure_events.csv
Columns:
- event_id
- asset_id
- workflow_id
- pressure_type
- event_count
- severity_estimate

## Why this matters
The first prototype needs realistic enough synthetic data to prove the scoring logic without requiring live enterprise integration.