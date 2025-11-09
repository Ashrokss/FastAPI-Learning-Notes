# What You'll Build
In this module I have demonstrated a simple __*Item Management System*__ where you can:

- Add new items with names and descriptions
- View all items in a list
- Edit existing items
- Delete items you no longer need

This example covers the most used http methods .

![alt text](image.png)

# Database Preview :

![alt text](image-1.png)

# FastApi UI Swagger Preview :

![alt text](image-2.png)

# Part 1 : Backend Setup 

__Prerequisites__

Before we start, make sure you have:

- Basic knowledge of Python and JavaScript
- Python 3.7+ installed on your computer
- Node.js and npm installed
- A text editor (VS Code recommended)

## Step-by-Step Backend Setup

- Create a Virtual Environment :
 Run these commands in your cmd terminal
```python
uv init .
uv venv
.venv\Scripts\activate
```
## Install the Dependencies 
```python
uv add fastapi uvicorn sqlalchemy aiosqlite 
```
- __fastapi__: The main web framework
- __uvicorn__: A server that will run our FastAPI application
- __sqlalchemy__: A database toolkit that helps us work with databases
- __aiosqlite__: Allows async database operations with SQLite


## Create Backend Files
Create a backend directory and these files inside it:
```
root-app-directory/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
```
## Set Up the Database (database.py)
```python
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database URL for SQLite (it will create a file called test.db)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

# Create the database engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Create a SessionLocal class for database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create a Base class for our models
Base = declarative_base()
```
__Explanation__:

- We're using SQLite, a simple file-based database, for simplicity
- The engine is responsible for connecting to the database
- SessionLocal will be used to create database sessions
- Base is a class that our models will inherit from

## Create the Item Model (models.py)
```python
from sqlalchemy import Column, Integer, String
from database import Base

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, index=True)
```
__Explanation__:

- We're creating a table called "items" with three columns
- id is our primary key (unique identifier for each item)
- name and description will store text data
- index=True makes searching faster for these columns

## Create Pydantic Schemas (schemas.py)
```python
from pydantic import BaseModel

# Base schema with common attributes
class ItemBase(BaseModel):
    name: str
    description: str = None

# Schema for creating a new item
class ItemCreate(ItemBase):
    pass

# Schema for reading/returning an item (includes id)
class Item(ItemBase):
    id: int

    class Config:
        orm_mode = True
```
__Explanation__:

- Schemas define the structure of our data when sending/receiving from the API
- ItemCreate is used when creating a new item (doesn't need an ID yet)
- Item is used when returning data (includes the ID)
- orm_mode = True allows converting from database models to Pydantic models

## Create the Main FastAPI App (main.py)
```python
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import SessionLocal, engine
from fastapi.middleware.cors import CORSMiddleware

# Create all tables in the database
models.Base.metadata.create_all(bind=engine)

# Create the FastAPI application
app = FastAPI()

# Add CORS middleware to allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React's default port
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CREATE - Add a new item
@app.post("/items/", response_model=schemas.Item)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = models.Item(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# READ - Get all items
@app.get("/items/", response_model=list[schemas.Item])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = db.query(models.Item).offset(skip).limit(limit).all()
    return items

# READ - Get a single item by ID
@app.get("/items/{item_id}", response_model=schemas.Item)
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

# UPDATE - Update an existing item
@app.put("/items/{item_id}", response_model=schemas.Item)
def update_item(item_id: int, item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    for field, value in item.dict().items():
        setattr(db_item, field, value)

    db.commit()
    db.refresh(db_item)
    return db_item

# DELETE - Remove an item
@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(item)
    db.commit()
    return {"message": "Item deleted successfully"}
```
__Explanation__:
- We create endpoints for all CRUD operations (Create, Read, Update, Delete)
- Each endpoint has a specific HTTP method (@app.post, @app.get, etc.)
- The response_model parameter ensures our responses match the expected schema
- Depends(get_db) provides a database session for each request
- CORS middleware allows our React frontend to communicate with the backend

## Run the Backend Server
```python
cd backend
uvicorn main:app --reload
```
__Explanation__:

- uvicorn is the server that runs our FastAPI application
- main:app tells uvicorn to look for the app object in the main.py file
- --reload enables automatic reloading when we make code changes

Your API is now running at http://localhost:8000! Visit http://localhost:8000/docs to see the interactive documentation automatically generated by FastAPI.



# Part 2: Building the Frontend with React.js
React is a popular JavaScript library for building user interfaces. We'll create a simple interface to interact with our backend API.

## Step-by-Step Frontend Setup

- Create React App
From the project root directory, run:

##  Create a new React application called "frontend"
```
npx create-react-app frontend
cd frontend
```
__Explanation__:

- npx runs commands from npm packages without installing them globally
- create-react-app is a tool that sets up a modern React application with all the necessary configuration

## Install Axios for API Calls
```
npm install axios
```
__Explanation__:

- Axios is a library that makes it easier to send HTTP requests to our backend API

- React doesn't have built-in HTTP request capabilities, so we need a library like Axios

## Replace the Contents of App.js
- Open src/App.js and replace its contents with:
```jsx
import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

// Base URL for our backend API
const API_BASE = "http://localhost:8000";

function App() {
  // State variables to manage our data
  const [items, setItems] = useState([]);
  const [name, setName] = useState('');
  const [description, setDescription] = useState('');
  const [editingId, setEditingId] = useState(null);

  // useEffect hook runs when the component mounts
  useEffect(() => {
    fetchItems();
  }, []);

  // Function to fetch all items from the backend
  const fetchItems = async () => {
    try {
      const response = await axios.get(`${API_BASE}/items/`);
      setItems(response.data);
    } catch (error) {
      console.error("Error fetching items:", error);
    }
  };

  // Function to create a new item
  const createItem = async () => {
    try {
      const response = await axios.post(`${API_BASE}/items/`, {
        name,
        description
      });
      setItems([...items, response.data]);
      setName('');
      setDescription('');
    } catch (error) {
      console.error("Error creating item:", error);
    }
  };

  // Function to update an existing item
  const updateItem = async () => {
    try {
      const response = await axios.put(`${API_BASE}/items/${editingId}`, {
        name,
        description
      });
      setItems(items.map(item => item.id === editingId ? response.data : item));
      setEditingId(null);
      setName('');
      setDescription('');
    } catch (error) {
      console.error("Error updating item:", error);
    }
  };

  // Function to delete an item
  const deleteItem = async (id) => {
    try {
      await axios.delete(`${API_BASE}/items/${id}`);
      setItems(items.filter(item => item.id !== id));
    } catch (error) {
      console.error("Error deleting item:", error);
    }
  };

  // Function to start editing an item
  const startEdit = (item) => {
    setEditingId(item.id);
    setName(item.name);
    setDescription(item.description);
  };

  // Function to cancel editing
  const cancelEdit = () => {
    setEditingId(null);
    setName('');
    setDescription('');
  };

  return (
    <div className="App">
      <h1>CRUD App with FastAPI and React</h1>

      <div className="item-form">
        <h2>{editingId ? 'Edit Item' : 'Add New Item'}</h2>
        <input
          type="text"
          placeholder="Name"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />
        <input
          type="text"
          placeholder="Description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
        {editingId ? (
          <>
            <button onClick={updateItem}>Update</button>
            <button onClick={cancelEdit}>Cancel</button>
          </>
        ) : (
          <button onClick={createItem}>Create</button>
        )}
      </div>

      <div className="items-list">
        <h2>Items</h2>
        {items.length === 0 ? (
          <p>No items found</p>
        ) : (
          <ul>
            {items.map(item => (
              <li key={item.id}>
                <h3>{item.name}</h3>
                <p>{item.description}</p>
                <button onClick={() => startEdit(item)}>Edit</button>
                <button onClick={() => deleteItem(item.id)}>Delete</button>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}

export default App;
```
__Explanation__:

- We use React hooks (useState, useEffect) to manage state and side effects

- *API_BASE * points to our backend server

- Each function makes an API call using Axios and updates the UI accordingly

- The form changes between "Create" and "Edit" mode based on whether we're editing an existing item

## Update the CSS (App.css)
- Replace the contents of src/App.css with:
```css
.App {
  text-align: center;
  padding: 20px;
  font-family: Arial, sans-serif;
}

.item-form {
  margin: 20px 0;
  padding: 20px;
  border: 1px solid #ccc;
  border-radius: 5px;
  max-width: 500px;
  margin-left: auto;
  margin-right: auto;
  background-color: #f9f9f9;
}

.item-form input {
  display: block;
  margin: 10px auto;
  padding: 10px;
  width: 80%;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.item-form button {
  margin: 5px;
  padding: 10px 15px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  background-color: #4CAF50;
  color: white;
}

.item-form button:hover {
  background-color: #45a049;
}

.items-list ul {
  list-style-type: none;
  padding: 0;
  max-width: 600px;
  margin: 0 auto;
}

.items-list li {
  border: 1px solid #eee;
  margin: 10px 0;
  padding: 15px;
  border-radius: 5px;
  background-color: #fff;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.items-list button {
  margin: 0 5px;
  padding: 5px 10px;
  border: none;
  border-radius: 3px;
  cursor: pointer;
}

.items-list button:first-child {
  background-color: #2196F3;
  color: white;
}

.items-list button:last-child {
  background-color: #f44336;
  color: white;
}

.items-list button:hover {
  opacity: 0.8;
}
```
## Run the React Application
```
npm start
```
- Your React app will open at http://localhost:3000. You should now be able to add, view, edit, and delete items!

## Part 3: Connecting Backend and Frontend
The magic happens through HTTP requests between the frontend and backend:

- Frontend (React): Makes requests using Axios to specific URLs

- Backend (FastAPI): Listens for these requests, processes them, and returns responses

- Frontend (React): Updates the UI based on the responses

## Key Connection Points:

- API_BASE Constant: const API_BASE = "http://localhost:8000" tells the frontend where to find the backend

- CORS Middleware: The CORSMiddleware in FastAPI allows the frontend to make requests from a different domain (localhost:3000) to the backend (localhost:8000)

#### HTTP Methods:

- axios.get() → @app.get() (Read)
- axios.post() → @app.post() (Create)
- axios.put() → @app.put() (Update)
- axios.delete() → @app.delete() (Delete)
## Data Flow:

- User interacts with React UI
- React sends HTTP request to FastAPI
- FastAPI processes request (reads/writes to database)
- FastAPI sends response back to React
- React updates UI based on response