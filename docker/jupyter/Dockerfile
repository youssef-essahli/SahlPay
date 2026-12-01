
# Utiliser Python 3.8 pour correspondre aux Spark Workers
FROM python:3.8-slim-bookworm

# Installer Java 17
RUN apt-get update && apt-get install -y --no-install-recommends \
    openjdk-17-jre-headless \
    procps \
    && rm -rf /var/lib/apt/lists/*

# Configuration Java
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH="${JAVA_HOME}/bin:${PATH}"

# Configuration Python pour Spark
ENV PYSPARK_PYTHON=python3
ENV PYSPARK_DRIVER_PYTHON=python3

# Installer PySpark et JupyterLab
RUN pip install --no-cache-dir \
    pyspark==3.5.7 \
    jupyterlab

WORKDIR /workspace

EXPOSE 8888 7078 7079

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root", "--ServerApp.token=sahlpay-dev-token"]
