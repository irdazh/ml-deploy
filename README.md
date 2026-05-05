# ML Models Deployment
An ATM project from [ML mastery website](https://machinelearningmastery.com/a-practical-guide-to-deploying-machine-learning-models/)



## Initialization
1. py -3.14 -m venv .venv
2. source .venv/Scripts/activate
3. git init --> code .gitignore
4. code README.md
5. mkdir app model notebook
6. pip install

## Steps By
1. Build a model
2. Create an API to server model predictions
3. containerizing the API
4. deploy to the cloud


## Tech Stack
1. Scikit-learn, FastAPI, and Docker

## Next Step
1. Run the scripts -->  python file.py
2. Create the FastAPI app
3. Run app --> app.main:app --reload
4. Create the docker file
5. Build the docker --> docker build -t name-api . (dot)
6. Run --> docker run -d -p 80:80 name-api
7. Tag & Push to Docker Hub
8. (Optionally) download the docker

