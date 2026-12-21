FROM python:3.12-slim
WORKDIR /lab
COPY fentlab/ ./fentlab/
USER 65534:65534
ENTRYPOINT ["python", "-B", "-m", "fentlab"]
CMD ["verify", "--all"]
