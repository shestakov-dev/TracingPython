"""
httpbin application with OpenTelemetry instrumentation for Jaeger tracing
"""
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.instrumentation.flask import FlaskInstrumentor

# Import httpbin app
from httpbin import app

# Create a resource to identify the service
resource = Resource.create({
    "service.name": "httpbin-tracing-demo",
    "service.version": "1.0.0",
    "deployment.environment": "development"
})

# Set up the tracer provider
trace.set_tracer_provider(TracerProvider(resource=resource))
tracer_provider = trace.get_tracer_provider()

# Configure Jaeger exporter
jaeger_exporter = JaegerExporter(
    agent_host_name="jaeger",  # Docker service name
    agent_port=6831,
)

# Add the span processor to the tracer provider
span_processor = BatchSpanProcessor(jaeger_exporter)
tracer_provider.add_span_processor(span_processor)

# Instrument Flask application
FlaskInstrumentor().instrument_app(app)

if __name__ == '__main__':
    # Run httpbin on port 80 to match the original httpbin behavior
    app.run(host='0.0.0.0', port=80, debug=False)
