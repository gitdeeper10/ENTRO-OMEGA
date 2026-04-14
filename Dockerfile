# ENTRO-OMEGA (E-LAB-10) Dockerfile
FROM python:3.11-slim

LABEL maintainer="Samir Baladi <gitdeeper@gmail.com>"
LABEL description="ENTRO-OMEGA: Grand Unification of Informational Entropy"
LABEL version="1.0.0"
LABEL doi="10.5281/zenodo.[E-LAB-10-DOI]"

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY entro_omega/ ./entro_omega/
COPY bin/ ./bin/
COPY examples/ ./examples/

RUN pip install -e .

ENTRYPOINT ["python", "bin/run_simulation.py"]
CMD ["--help"]
