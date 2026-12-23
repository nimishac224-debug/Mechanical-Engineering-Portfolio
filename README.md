# Mechanical Engineering Portfolio

A collection of AI-assisted computational engineering experiments and interactive simulations, covering mechanical design, manufacturing, energy and operations research.

| Project | Result |
|---|---|
| [Predictive maintenance](predictive-maintenance/) | Synthetic vibration classification; regenerate metrics with build.py |
| [EV battery thermal analysis](ev-battery-thermal/) | Cooling sensitivity with analytical verification check |
| [Q-learning scheduling](q-learning-scheduling/) | Compare learned scheduling policy against exhaustive optimum |
| [Automotive component optimization](automotive-component-optimization/) | Beam sizing under stress and deflection constraints |
| [Heat exchanger analysis](heat-exchanger-analysis/) | Effectiveness–NTU comparison |
| [Inventory optimization](inventory-optimization/) | Forecasting, EOQ and reorder point |
| [EV Lab](ev-lab/) | Interactive browser-based vehicle physics simulator |
| [FactoryOS](factory-os/) | Playable manufacturing operations simulation |

## Live applications
- [MechVerse](https://mechverse-nimi-nimi-5392.vercel.app) — seven interactive engineering experiments.
- [FactoryOS Pro](https://factoryos-pro-nimi-nimi-5392.vercel.app) — manufacturing operations simulator.

## Reproduce
```bash
pip install -r requirements.txt
python build.py
python automotive-component-optimization/model.py
python heat-exchanger-analysis/model.py
python inventory-optimization/model.py
```
The script generates plots and result files in each project directory. These are educational simulations, not experimental or industrial validation. Review and extend before claiming personal authorship.
