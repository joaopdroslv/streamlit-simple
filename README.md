# Streamlit

Streamlit is an open-source Python framework that makes it easy to create and share interactive, data-driven web applications.
It allows developers and data scientists to build dashboards, visualizations, and tools directly from Python scripts without needing front-end development skills, offering instant UI updates and a fast development cycle.

## Explaining this repo

This repository is only for the purpose of understanding how an extremely simple Streamlit application works.

## Streamlit documentation

[Click here to see oficial documentation](https://docs.streamlit.io/)

## How to run

### Build image

```bash
docker build -t streamlit-dashboard .
```

### Run container

```bash
docker run -p 8501:8501 streamlit-dashboard
```