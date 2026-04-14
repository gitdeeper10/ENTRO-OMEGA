
🚀 Deployment Guide for ENTRO-OMEGA

Package Deployment (PyPI)

Prerequisites

```bash
pip install build twine
```

Build Package

```bash
python -m build
```

Upload to PyPI (Production)

```bash
twine upload dist/*
```

---

Docker Deployment

Build Image

```bash
docker build -t entro-omega:latest .
```

Run Container

```bash
docker run -it --rm entro-omega:latest --steps 1000 --theta_base 0.55 --gamma 0.40
```

---

CI/CD Pipeline (GitLab CI)

The .gitlab-ci.yml includes:

1. Test - Run unit tests on Python 3.11-3.12
2. Build - Create PyPI package
3. Deploy - Auto-deploy to PyPI on tags

Trigger Deployment

```bash
git tag v1.0.0
git push origin v1.0.0
```

---

Netlify Deployment (Documentation)

```bash
cd Netlify/
netlify deploy --prod
```

Configuration

· Site name: entro-omega.netlify.app
· Publish directory: Netlify/

---

Repository Mirrors

```bash
git push github main
git push gitlab main
git push bitbucket main
git push codeberg main
```

---

Verification

```bash
pip install entro-omega
curl https://doi.org/10.5281/zenodo.[E-LAB-10-DOI]
curl https://entro-omega.netlify.app
```

---

For production deployments, ensure all tests pass and documentation is up to date.
