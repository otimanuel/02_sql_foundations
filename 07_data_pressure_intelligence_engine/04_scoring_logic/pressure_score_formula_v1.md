# Pressure Score Formula v1

## Goal
Create a simple first-pass formula to rank data assets by total pressure.

## Initial components
Pressure Score =
(Storage Cost Score * 0.20) +
(Access Intensity Score * 0.15) +
(Duplication Score * 0.15) +
(Ownership Risk Score * 0.10) +
(Retention Misfit Score * 0.15) +
(Movement Burden Score * 0.10) +
(Governance Gap Score * 0.05) +
(AI Amplification Score * 0.10)

## Scale
Each component is scored from 1 to 5.

## Interpretation
- 1.0–1.9 = low pressure
- 2.0–2.9 = moderate pressure
- 3.0–3.9 = high pressure
- 4.0–5.0 = critical pressure

## Notes
This is only a first scoring draft.
Later versions should include trust, security, and compliance overlay weighting.