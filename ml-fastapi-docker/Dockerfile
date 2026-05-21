# Use the official lightweight Python image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /code

# Copy the requirements file into the container
COPY ./requirements.txt /code/requirements.txt

# Install dependencies (no-cache-dir keeps the image small)
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Create a non-root user for security best practices
RUN useradd -m myuser
USER myuser

# Copy the app code into the container
COPY ./app /code/app

# Expose the port the app runs on
EXPOSE 8000

# Command to run the application using uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
