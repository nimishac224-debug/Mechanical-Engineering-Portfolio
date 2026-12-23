# Mechanical Engineering Portfolio

Eight reproducible, AI-assisted computational engineering demonstrations for learning and review.

| Project | Result |
|---|---|
| [Predictive maintenance](predictive-maintenance/) | Synthetic vibration classification; regenerate metrics with build.py |
| [EV battery thermal analysis](ev-battery-thermal/) | Cooling sensitivity verified against analytical solution |
| [Q-learning scheduling](q-learning-scheduling/) | Compare learned scheduling policy against exhaustive optimum |

| [Automotive component optimization](automotive-component-optimization/) | Beam sizing under stress and deflection constraints |
| [Heat exchanger analysis](heat-exchanger-analysis/) | Effectiveness–NTU comparison |
| [Inventory optimization](inventory-optimization/) | Forecasting, EOQ and reorder point |

| [EV Lab](ev-lab/) | Interactive browser-based vehicle physics simulator |

| [FactoryOS](factory-os/) | Playable manufacturing operations simulation |

## Reproduce
```bash
pip install -r requirements.txt
python build.py
python automotive-component-optimization/model.py
python heat-exchanger-analysis/model.py
python inventory-optimization/model.py
```
The script generates plots and result files in each project directory. These are educational simulations, not experimental or industrial validation. Review and extend before claiming personal authorship.
