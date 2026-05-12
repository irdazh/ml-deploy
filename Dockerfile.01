# the tutorial use python 3.11 as the base image, but since I use hmm
FROM python:3.14-slim

# Set the WD inside the container
WORKDIR /code

# Copy the requirements file 
COPY ./requirements.txt /code/requirements.txt

# Install the dependencies
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy the app folder to the container
COPY ./app /code/app

# Copy the model directory to the container
COPY ./model /code/model

# Expose the port that the app will run on
EXPOSE 80

# Command to run the app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "80"]