# Mechanical Engineering Portfolio

Three reproducible, AI-assisted computational engineering demonstrations for learning and review.

| Project | Result |
|---|---|
| [Predictive maintenance](predictive-maintenance/) | 94% held-out synthetic classification accuracy |
| [EV battery thermal analysis](ev-battery-thermal/) | Cooling sensitivity verified against analytical solution |
| [Q-learning scheduling](q-learning-scheduling/) | Total tardiness 7 versus 13 for input order; matches exhaustive optimum |

## Reproduce
```bash
pip install -r requirements.txt
python build.py
```
The script generates plots and result files in each project directory. These are educational simulations, not experimental or industrial validation. Review and extend before claiming personal authorship.
