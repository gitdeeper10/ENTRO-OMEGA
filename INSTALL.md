
📦 Installation Guide for ENTRO-OMEGA

Quick Install (PyPI)

```bash
pip install entro-omega
```

Install from Source

```bash
git clone https://github.com/gitdeeper10/ENTRO-OMEGA.git
cd ENTRO-OMEGA
pip install -e .
```

Verify Installation

```python
import entro_omega
print(entro_omega.__version__)  # 1.0.0
print(entro_omega.__doi__)      # 10.5281/zenodo.[E-LAB-10-DOI]
```

```bash
python bin/run_simulation.py --steps 100 --verbose
```

---

Requirements

Package Version Required
Python 3.11+ ✅ Yes
numpy - ❌ No (pure Python)

---

Platform Support

Platform Support
Linux ✅ Fully tested
macOS ✅ Compatible
Windows ✅ Compatible
Termux (Android) ✅ Compatible

---

Docker Installation

```bash
docker pull gitdeeper10/entro-omega:latest
docker run --rm entro-omega --help
```

---

Uninstall

```bash
pip uninstall entro-omega
```

---

For issues, open a ticket on GitHub/GitLab.
