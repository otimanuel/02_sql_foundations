# Batch Processing Concept

## Goal
Describe how the local prototype could later process more than one record in a repeatable way.

## Basic concept
1. load multiple input records
2. validate each record
3. normalize each record
4. derive hints for each record
5. build an output record for each
6. return or save a list of outputs

## Why this matters
A system becomes more useful when it can process collections of records rather than only one item at a time.