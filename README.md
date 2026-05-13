# ML Model Deployment

<!-- 

1. Problem, approach, tools, results, insights, deployment, conclusion, limitations & future work

 -->

An ATM project from [ML mastery website](https://machinelearningmastery.com/a-practical-guide-to-deploying-machine-learning-models/), a practical guide on deploying ML models. 

![preview](/image/preview.png)

Here's the link: https://irdazh-ml-deploy.hf.space 

## Problem 

Well, I have done a lot of ML projects. 

However, most of the time, I only worked on getting the data cleaned, showing descriptive statistics and EDA, building and optimizing the model, then lastly, do some evaluation and model explanation. 

I rarely deployed the model. At least before this point. 

Therefore, now, let's have a proper baseline on deploying a model. We will use another boring dataset named `california housing` from Scikit-learn package. 

## Approach

Based on the website page, I followed these steps:
1. Building an ML model with Scikit-learn
2. Creating a REST API to serve predictions using FastAPI
3. Containerizing the API using Docker

Next, let's make things much spicier, with a todo list
1. Streamlit UI
2. The more model the merrier 
3. Dockerfile for HF space
4. Separating the schema and functions into another file sounds good, but for now, it was way too complicated, no?

As for modeling step, here are some misc

1. I did skip cleaning and EDA (hush, be quiet please)
2. Only used 4 features: `['MedInc', 'AveRooms', 'AveOccup', 'HouseAge']` 
2. A simple linear regression model and GB
3. 80/20 data split with MSE and R2 evaluation metrics


## Tools

As stated earlier,
1. Scikit-learn
2. FastAPI
3. Docker

## Results & Insights

1. Pretty sure the data is cleaned already
2. LR model got MSE: 0.6575 and R2: 0.4983
3. GB model got MSE: 0.4507 and R2: 0.6560
4. For simplicity, we will deploy LR model instead, although the R2 is way too low (LOL) -> Decided to deploy both models.

## Deployment

1. Following the tutorial, we will deploy them directly using FastAPI
2. Then, make a Dockerfile so that i can be shipped somewhere else nicely
3. Sure, lastly, hosted it via Hugging Face space

## Conclusion

So, what I learnt
1. A simple model training using script
2. Result in a not so good model, but well, that's enough for now
3. Serving the model using FastAPI
4. Containerization using Docker

## Limitations & Future Work

1. Uhm, maybe just host the model in HF and call it using API things? Can't you do that? Hohoho. Just like when we do chatbot-ai thingies?
2. It's just a prototype, but nevertheless. LOL. 

<div align="center"> *** </div>

## Misc. 

### Initialization
1. py -3.14 -m venv .venv
2. source .venv/Scripts/activate --> which python
3. git init --> code .gitignore
4. code README.md
5. mkdir app model notebook
6. pip install uvicorn fastapi streamlit scikit-learn ipykernel joblib

### Steps By
1. Build a model
2. Create an API to server model predictions
3. containerizing the API
4. deploy to the cloud


### Tech Stack
1. Scikit-learn, FastAPI, and Docker

### Next Step
1. Run the scripts -->  python file.py
2. Create the FastAPI app
3. Run app --> app.main:app --reload
4. Create the docker file
5. Build the docker --> docker build -t name-api . (dot)
6. Run --> docker run -d -p 80:80 name-api
7. Tag & Push to Docker Hub
8. (Optionally) download the docker

