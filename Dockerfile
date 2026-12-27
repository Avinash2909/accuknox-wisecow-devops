
FROM ubuntu:24.04

# Install application dependencies
RUN apt-get update && apt-get install -y \
    fortune-mod \
    cowsay \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# Set application directory
WORKDIR /app

# Copy application source code
COPY wisecow.sh .

# Make script executable
RUN chmod +x wisecow.sh

# Add cowsay to PATH
ENV PATH="/usr/games:${PATH}"

# Expose application port
EXPOSE 4499

# Start the application
CMD ["./wisecow.sh"]
