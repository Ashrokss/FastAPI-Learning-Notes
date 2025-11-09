# 🔀 Path Parameters
Path parameters are dynamic segments of a URL path used to identify a specific resource.

## ⚙️Example:
```python
@app.get("/patient/{patient_id}")
def view_patient(patient_id:str = Path(...,description="ID of the Patient",example='P001')):
    data = load_data()
    
    if patient_id in data:
        return data[patient_id]
    return {'error':'Patient Not found'}
```
__Note__ : In the above example patient_id is the path parameter that user/client will provide to fetch the information of a specific patient .

# Path() Function :
This function in FastAPI is used to provide metadata, validation rules, and documentation hints for path parameters in your API endpoints. 

- Title 
- Description
- Example 
- ge(Greater than or Equal)
- gt(Greater than)
- le(Less than or Equal)
- lt(Less than) 
- Min_length 
- Max_length
- regex

# HTTP Status Code :

Http Status codes are __3-digit numbers__ returned by a web server (like Fast API) to indicate the result of a client's request (lime from a browser or API Consumer ).

They help client (browser , frontend , mobile app etc ) understand :
- whether the request was successful
- whether something went wrong 
- and what kind of issue occured (if any)

These Status code can be categorized into 4 categories :

# HTTP Status Codes Summary

| Category | Description | Meaning |
|-----------|--------------|----------|
| ✅ **2xx – Success** | The request was successfully received and processed. | |
| 🔄 **3xx – Redirection** | Further action needs to be taken (e.g., redirect). | |
| ⚠️ **4xx – Client Error** | Something is wrong with the request from the client. | |
| ❌ **5xx – Server Error** | Something went wrong on the server side. | |

---

## Common HTTP Status Codes

| Code | Meaning | Description / Example |
|------|----------|------------------------|
| **200 OK** | Standard success | A `GET` or `POST` request succeeded. |
| **201 Created** | Resource created | After a `POST` that creates something. |
| **204 No Content** | Success, but no data returned | Often used after a `DELETE` request. |
| **400 Bad Request** | Malformed or invalid request | Missing field, wrong data type, etc. |
| **401 Unauthorized** | No/invalid authentication | Login required. |
| **403 Forbidden** | Authenticated, but no permission | Logged in but not allowed. |
| **404 Not Found** | Resource doesn’t exist | Example: Patient ID not in DB. |

---

## Server Error Codes (5xx)

| Code | Meaning | Description / Example |
|------|----------|------------------------|
| **500 Internal Server Error** | Generic failure | Something broke on the server. |
| **502 Bad Gateway** | Gateway (like Nginx) failed to reach backend | Usually caused by upstream server issues. |
| **503 Service Unavailable** | Server is down or overloaded | Temporary outage or maintenance. |

---

✅ **2xx (Success)** → Everything worked as expected.  
⚠️ **4xx (Client Error)** → Problem with the request.  
❌ **5xx (Server Error)** → Server failed to handle the request.


# Using `HTTPException` in FastAPI

`HTTPException` is a special built-in exception in **FastAPI** used to **return custom HTTP error responses** when something goes wrong in your API.

---

## Why use `HTTPException`?

Instead of returning a normal JSON response or crashing the server, you can **gracefully raise an error** with:

- ✅ A proper **HTTP status code** (like `404`, `400`, `403`, etc.)
- 📝 A **custom error message**
- 🧩 *(Optional)* **extra headers**

---

### Example:

```python
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/items/{item_id}")
def read_item(item_id: int):
    if item_id == 0:
        raise HTTPException(
            status_code=404,
            detail="Item not found",
            headers={"X-Error": "ItemNotFound"}
        )
    return {"item_id": item_id}
```


# 🔍 Query Parameters in FastAPI

**Query parameters** are optional key–value pairs appended to the end of a URL, used to **pass additional data** to the server in an **HTTP request**.  
They’re typically used for **filtering**, **sorting**, **searching**, and **pagination** — without altering the endpoint path itself.

---

## 🧩 Example

```text
/patients?city=Delhi&sort_by=age
````

* The `?` marks the start of query parameters.
* Each parameter is a **key=value** pair.
* Multiple parameters are separated by `&`.

In this case:

* `city=Delhi` → a query parameter for **filtering**
* `sort_by=age` → a query parameter for **sorting**

---

## ⚙️ Common Usage Examples

| Example                                      | Purpose                                            |
| -------------------------------------------- | -------------------------------------------------- |
| `/patients/view?sort_by=weight&order=asc`    | Sort patient list by **weight** in ascending order |
| `/patients/view?sort_by=height&order=desc`   | Sort by **height** in descending order             |
| `/patients/view?sort_by=last_done&order=asc` | Sort by **last_done** date                         |
| `/patients/view?sort_by=bmi&order=desc`      | Sort by **BMI**                                    |

📝 The `order` parameter (e.g. `asc` / `desc`) is **optional** — default order can be applied when not provided.



# ⚙️ FastAPI `Query()` Function

`Query()` is a utility function provided by **FastAPI** to **declare**, **validate**, and **document** query parameters in your API endpoints.


## 🧩 It allows you to:

- ✅ **Set default values**
- 🧠 **Enforce validation rules**
- 🏷️ **Add metadata** like description, title, and examples



## 🧠 Common Parameters of `Query()`

| Parameter | Purpose |
|------------|----------|
| **default** | Set default value (e.g., `Query(0)`) |
| **title** | Displayed as the parameter title in API docs |
| **description** | Adds a detailed explanation in Swagger UI |
| **example / examples** | Provides sample input values for documentation |
| **min_length**, **max_length** | Validate string length |
| **ge**, **gt**, **le**, **lt** | Validate numeric bounds (`greater-equal`, `greater-than`, `less-equal`, `less-than`) |
| **regex** | Validate input using a regular expression (pattern match for strings) |

---

### 🔖 Key Notes

* `Query()` lets you:

  * Set default values → `Query("default_value")`
  * Define metadata for API docs (Swagger)
  * Provide simple inputs
  * Validate string length and values
  * Add examples and descriptions
* Appears clearly in **Swagger UI** for better documentation









