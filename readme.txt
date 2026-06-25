# Task 1: HTML Structure and Basic Server (Django)

## Objective

The objective of this task is to understand how server-side rendering works in Django and how form data is submitted from the client to the server.

Through this task, we learn:

* Creating HTML forms
* Handling form submissions
* Configuring URLs and Views
* Rendering dynamic HTML using Django Templates
* Understanding the request-response cycle

---

# Project Structure

```
project/
│
├── manage.py
│
├── project/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
└── app/
    ├── views.py
    ├── urls.py
    ├── templates/
    │   └── form.html
    └── ...
```

---

# Step 1: Create HTML Form

Create a template file:

`templates/form.html`

```html
<!DOCTYPE html>
<html>
<head>
    <title>User Form</title>
</head>
<body>

    <h2>User Information Form</h2>

    <form method="POST">
        {% csrf_token %}

        <label>Name:</label>
        <input type="text" name="name">

        <br><br>

        <label>Email:</label>
        <input type="email" name="email">

        <br><br>

        <button type="submit">Submit</button>
    </form>

</body>
</html>
```

Purpose:

* Collect user input
* Send data to the server using POST request

---

# Step 2: Create View

`views.py`

```python
from django.shortcuts import render

def user_form(request):

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")

        context = {
            "name": name,
            "email": email
        }

        return render(request, "result.html", context)

    return render(request, "form.html")
```

Purpose:

* Receive form data
* Process submitted information
* Send data to template

---

# Step 3: Create URL Endpoint

`app/urls.py`

```python
from django.urls import path
from .views import user_form

urlpatterns = [
    path('', user_form, name='user_form'),
]
```

`project/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls')),
]
```

Purpose:

* Connect URL requests to views
* Create endpoint for form submission

---

# Step 4: Create Result Template

`templates/result.html`

```html
<!DOCTYPE html>
<html>
<head>
    <title>Result</title>
</head>
<body>

    <h2>Submitted Data</h2>

    <p>Name: {{ name }}</p>
    <p>Email: {{ email }}</p>

</body>
</html>
```

Purpose:

* Display submitted user information
* Demonstrate server-side rendering

---

# Step 5: Run Server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000
```

Enter:

* Name
* Email

Click Submit.

The server processes the data and dynamically renders a new HTML page displaying the submitted information.

---

# Request-Response Flow

```
User Opens Form Page
        ↓
Django View Loads form.html
        ↓
User Enters Data
        ↓
POST Request Sent
        ↓
View Receives Data
        ↓
request.POST
        ↓
Context Dictionary Created
        ↓
result.html Rendered
        ↓
Response Sent To Browser
```

---

# Concepts Learned

## HTML Forms

Used to collect data from users.

```html
<form method="POST">
```

---

## POST Request

Sends user data to the server securely.

```python
request.POST
```

---

## URLs

Map browser requests to views.

```python
path('', user_form)
```

---

## Views

Contain application logic.

```python
def user_form(request):
```

---

## Templates

Generate dynamic HTML pages.

```html
{{ name }}
```

---

## Server-Side Rendering

HTML is generated on the server before being sent to the browser.

Example:

```python
return render(request, "result.html", context)
```

Django replaces:

```html
{{ name }}
```

with actual data and sends completed HTML to the browser.

---

# Outcome

Successfully built a Django application that:

* Accepts user input through HTML forms
* Handles form submissions
* Processes POST requests
* Uses URL routing
* Uses Views for business logic
* Dynamically renders HTML using Django Templates
* Demonstrates the concept of Server-Side Rendering (SSR)

```
```
