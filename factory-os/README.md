# FactoryOS
A playable 120-shift manufacturing simulation with three serial workstations, finite raw stock, work-in-process buffers, stochastic demand and equipment failures, maintenance, capacity upgrades, purchasing lead times and operating cash flow.

Open index.html in a modern browser. No dependencies. Start, pause, advance shifts, adjust intensity and reorder point, choose a maintenance policy, and export CSV history. Reset uses the same pseudorandom seed; policies may consume random draws differently, so this is not a controlled common-random-numbers experiment.

## Engineering model
Throughput is limited by beginning-of-shift upstream inventory, rated capacity, intensity and machine health. Wear increases with utilization. Failure probability increases with degradation. Maintenance resets health; breakdowns incur repair cost and downtime. Inventory holding, backlog and operating costs reduce cash. Revenue is recognized on shipment; displayed profit is net cash flow, not accrual accounting. All parameters are illustrative. No claim of industrial calibration or AI predictive model; condition-based maintenance uses a threshold.

## Experiments
Compare maintenance policies and production intensity; export history and examine throughput, backlog and cash. Investigate bottlenecks by changing capacity. Browser testing and formal validation remain outstanding.
