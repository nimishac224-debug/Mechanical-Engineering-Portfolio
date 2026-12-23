# Q-learning job sequencing
Single machine, four jobs with processing times [3,7,2,5] and due dates [5,10,4,12]. State is completed-job bitmask; elapsed time follows from that mask. Action selects an unfinished job. Reward is negative incremental tardiness. Compare learned policy with earliest due date and exhaustive optimum. Fixed illustrative instance, not industrial validation. Run `python build.py` from root to generate comparison plot.
Interview: explain state, action, reward, exploration and why makespan is invariant in this example.
