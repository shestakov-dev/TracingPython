FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*

# Copy httpbin source
COPY httpbin /app/httpbin
COPY setup.py /app/
COPY MANIFEST.in /app/

# Install compatible werkzeug version first, then httpbin
RUN pip install --no-cache-dir --trusted-host pypi.org --trusted-host files.pythonhosted.org 'werkzeug<2.1' && \
    pip install --no-cache-dir --trusted-host pypi.org --trusted-host files.pythonhosted.org /app

# Copy OpenTelemetry instrumentation requirements
COPY requirements.txt /app/
RUN pip install --no-cache-dir --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt

# Copy instrumentation script
COPY instrumented_app.py /app/

# Expose the httpbin port
EXPOSE 80

# Run the instrumented application
CMD ["python", "instrumented_app.py"]
