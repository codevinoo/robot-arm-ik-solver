# Robot Arm IK Solver

[![Python](https://img.shields.io/badge/python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Inverse and forward kinematics for serial manipulator arms. Supports 2-link planar arms and 3-DOF articulated arms with Jacobian-based iterative IK.

## Features

- Forward kinematics via Denavit-Hartenberg parameters
- Analytical IK for 2-link planar arms
- Numerical IK via damped least-squares Jacobian pseudoinverse
- Joint limit enforcement
- Workspace visualization

## Quick start

```bash
pip install -r requirements.txt
make demo
```

## Usage

```bash
python -m ik solve --x 0.3 --y 0.4 --arm 2link
python -m ik fk --joints 0.5,1.2 --arm 2link
```

## License

MIT — see [LICENSE](LICENSE).
