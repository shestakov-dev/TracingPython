# 2025-12-18-Traces

Distributed Tracing Demo with Jaeger and OpenTelemetry using httpbin

## Overview

This project demonstrates distributed tracing using:
- **Jaeger**: Open-source distributed tracing platform with UI
- **OpenTelemetry**: Instrumentation for Flask application
- **httpbin**: HTTP Request & Response Service (from https://github.com/postmanlabs/httpbin/)

## Prerequisites

- Docker
- Docker Compose

## Quick Start

1. **Start the services:**
   ```bash
   docker compose up -d
   ```

2. **Access the services:**
   - httpbin Application: http://localhost
   - Jaeger UI: http://localhost:16686

3. **Generate traces by calling httpbin endpoints:**
   ```bash
   # Test various endpoints
   curl http://localhost/get
   curl http://localhost/post -X POST -d "test=data"
   curl http://localhost/delay/2
   curl http://localhost/status/200
   curl http://localhost/headers
   curl http://localhost/user-agent
   curl http://localhost/uuid
   ```

4. **View traces in Jaeger UI:**
   - Open http://localhost:16686
   - Select "httpbin-tracing-demo" from the Service dropdown
   - Click "Find Traces" to see all traces
   - Click on individual traces to see detailed span information

## Architecture

```
┌─────────────────┐         ┌─────────────────┐
│    httpbin      │────────▶│     Jaeger      │
│   (Port 80)     │  Traces │  (Port 16686)   │
└─────────────────┘         └─────────────────┘
```

### Components

1. **httpbin** (from postmanlabs/httpbin):
   - HTTP Request & Response Service
   - Provides various testing endpoints
   - Originally created by Kenneth Reitz

2. **OpenTelemetry Instrumentation** (`instrumented_app.py`):
   - Configures OpenTelemetry SDK
   - Sets up Jaeger exporter
   - Auto-instruments Flask application

3. **Jaeger**:
   - All-in-one deployment with UI
   - Receives traces via Thrift protocol (port 6831)
   - Web UI available at port 16686

## httpbin Endpoints

httpbin provides numerous endpoints for testing HTTP requests:

### Request Inspection
- `GET /get` - Returns GET request data
- `POST /post` - Returns POST request data
- `PUT /put` - Returns PUT request data
- `DELETE /delete` - Returns DELETE request data
- `PATCH /patch` - Returns PATCH request data

### Response Formats
- `GET /json` - Returns JSON data
- `GET /html` - Returns HTML page
- `GET /xml` - Returns XML data
- `GET /robots.txt` - Returns robots.txt

### Response Inspection
- `GET /headers` - Returns request headers
- `GET /ip` - Returns origin IP
- `GET /user-agent` - Returns user agent string
- `GET /uuid` - Returns a UUID4

### Status Codes
- `GET /status/:code` - Returns specified HTTP status code

### Dynamic Data
- `GET /delay/:n` - Delays response by n seconds (max 10)
- `GET /stream/:n` - Streams n lines
- `GET /bytes/:n` - Returns n random bytes

And many more! See http://httpbin.org for complete documentation.

## Viewing Traces

1. Open Jaeger UI: http://localhost:16686
2. Select "httpbin-tracing-demo" from the Service dropdown
3. Adjust time range if needed
4. Click "Find Traces"
5. Explore individual traces to see:
   - Request duration
   - Span hierarchy
   - Tags and logs
   - Service dependencies

## Development

### Running Locally (without Docker)

1. **Install dependencies:**
   ```bash
   pip install -e .
   pip install -r requirements.txt
   ```

2. **Start Jaeger (using Docker):**
   ```bash
   docker run -d --name jaeger \
     -p 16686:16686 \
     -p 6831:6831/udp \
     jaegertracing/all-in-one:1.52
   ```

3. **Update Jaeger host in `instrumented_app.py`:**
   ```python
   jaeger_exporter = JaegerExporter(
       agent_host_name="localhost",  # Change from "jaeger" to "localhost"
       agent_port=6831,
   )
   ```

4. **Run the application:**
   ```bash
   python instrumented_app.py
   ```

## Stopping the Services

```bash
docker compose down
```

To remove volumes as well:
```bash
docker compose down -v
```

## Technologies Used

- **Python 3.11**: Programming language
- **httpbin**: HTTP Request & Response Service
- **OpenTelemetry**: Observability framework
  - `opentelemetry-api`: Core API
  - `opentelemetry-sdk`: SDK implementation
  - `opentelemetry-instrumentation-flask`: Flask auto-instrumentation
  - `opentelemetry-exporter-jaeger`: Jaeger exporter
- **Jaeger 1.52**: Distributed tracing backend and UI
- **Docker & Docker Compose**: Containerization and orchestration

## References

- [httpbin GitHub Repository](https://github.com/postmanlabs/httpbin/)
- [httpbin.org](http://httpbin.org) - Live httpbin instance
- [Jaeger Documentation](https://www.jaegertracing.io/docs/)
- [OpenTelemetry Python](https://opentelemetry-python.readthedocs.io/)
- [OpenTelemetry Flask Instrumentation](https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/flask/flask.html)
- [Istio Bookinfo](https://istio.io/latest/docs/examples/bookinfo/) - More complex microservices example