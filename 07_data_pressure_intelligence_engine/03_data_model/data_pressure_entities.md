# Data Pressure Entities

## Core entities

### 1. Data Asset
A dataset, file group, document store, table, bucket, vector collection, or archive unit that contributes to operational or AI-related data load.

### 2. Workflow
A process that creates, transforms, stores, retrieves, duplicates, summarizes, or moves data.

### 3. Storage Location
The place where a data asset lives, such as local storage, database, data lake, object storage, archive tier, or external SaaS system.

### 4. Access Pattern
How often and in what way the data is read, written, retrieved, queried, or transferred.

### 5. Owner
The team, function, or person accountable for a workflow or data asset.

### 6. Retention State
The current lifecycle state of data:
- hot
- warm
- cold
- archive
- delete candidate

### 7. Pressure Event
A signal that indicates stress, waste, risk, or inefficiency in the data estate.
Examples:
- duplicate storage
- low-value retention
- high retrieval frequency
- stale data accumulation
- unowned data asset
- cross-region movement
- excessive AI retrieval cost

## Why these entities matter
These entities allow the system to model pressure as a combination of:
- data existence
- movement
- usage
- ownership
- retention quality
- operational burden