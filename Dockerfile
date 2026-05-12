FROM python:3.14-slim

WORKDIR /code

# Install dependencies
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir -r /code/requirements.txt

# Copy application code
COPY ./app /code/app

# Copy model files
COPY ./model /code/model

# Expose api $PORT
EXPOSE 7860

# Script to run API on 8000 and Streamlit on 7860
RUN echo "#!/bin/bash\nuvicorn app.back:app --host 0.0.0.0 --port 8000 &\nstreamlit run app/ui.py --server.port 7860 --server.address 0.0.0.0" > start.sh
RUN chmod +x start.sh

CMD ["./start.sh"]

