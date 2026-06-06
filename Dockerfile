FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create cache directory
RUN mkdir -p .cache

# Expose port (if using SSE transport)
EXPOSE 3000

# Run the MCP server
CMD ["python", "-m", "src.server"]
