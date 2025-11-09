# What is an API?
APIs are mechanisms that enable two software components such as the frontend and the backend to communicate with each other using a defined set of rules ,protocols (http) and data formats (json)

![alt text](image.png)

# Analogy 
![alt text](image-1.png)

# Need for APIs
- Before APIs came into the picture Application were developed using __Monolithic Architecture__

__Monolithic Architecture__ : In this architecture the application is developed and deployed as one unified , tightly coupled unit .

*If one component goes down the whole application will shut down*

![alt text](image-2.png)


# API - ML Perspective

## Before :
![alt text](image-3.png)

__Before__: In many traditional setups the machine learning model and the application are tightly coupled — training, preprocessing, and inference often live inside the same codebase or deployment. This makes experimentation, independent scaling of inference, and fast model updates difficult. Teams can face long release cycles and operational friction when trying to serve models to multiple clients or move quickly from research to production.

## After :
![alt text](image-4.png)

__After__: With an API-first approach (for example exposing your model behind a small FastAPI service), the model becomes a standalone service that accepts input (JSON/images) and returns predictions over HTTP. This decoupling enables independent scaling, easier integration with other systems, faster CI/CD for models, simpler A/B testing, and clearer separation between application logic and ML serving.