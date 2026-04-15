# MVP v1 Scope

## Goal
Build a first diagnostic engine that uses structured input data to identify high-pressure assets and workflows, then outputs ranked recommendations.

## MVP inputs
- data asset registry
- workflow registry
- storage location data
- owner/team mapping
- access frequency estimates
- retention state
- basic AI usage indicators

## MVP outputs
- ranked pressure table
- top pressure assets
- top pressure workflows
- missing-owner flags
- low-fit retention flags
- duplicate or stale data flags
- initial intervention recommendations

## MVP constraints
- no live enterprise integrations yet
- use synthetic or manually created sample data
- focus on scoring logic and output clarity
- keep the first version explainable

## Success criteria
The first version should make a buyer or technical reviewer say:
- this is a real problem
- this output is useful
- this could become a serious decision system