# Use official Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

ADD https://dlcdn.apache.org/tomcat/tomcat-9/v9.0.109/bin/apache-tomcat-9.0.109.tar.gz .
# Copy source code
COPY . .

# set environment variables
ENV APP_MESSAGE="Hello, World from JHC2!"

EXPOSE 9090

# Default command
ENTRYPOINT ["ping"]
CMD [ "javahome.in" ]