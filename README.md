# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:28/11/2026
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## TECHNOLOGIES USED
- Python
- Django
- HTML
- CSS
- SQLite

## FEATURES
- View student records
- Add students through Django Admin
- Update student details through Django Admin
- Delete student records through Django Admin

## STUDENT DETAILS
- Reference Number
- Full Name
- Email
- Department
- Year of Study
- Date of Birth
- Gender
- Address

## HOW TO RUN

1. Install dependencies:
   pip install -r requirements.txt

2. Run migrations:
   python manage.py migrate

3. Start the server:
   python manage.py runserver

4. Open:
   http://127.0.0.1:8000/

## PROGRAM
delete.html code:

<!DOCTYPE html>
<html>

<head>

    <title>Delete Student</title>

</head>

<body>

    <h1>Delete Student</h1>

    <p>
        Are you sure you want to delete
        <strong>{{ student.full_name }}</strong>?
    </p>

    <form method="POST">

        {% csrf_token %}

        <button type="submit">
            Yes, Delete
        </button>

    </form>

    <br>

    <a href="{% url 'home' %}">
        Cancel
    </a>

</body>

</html>`




## OUTPUT
Admin page:
<img width="1906" height="1008" alt="image" src="https://github.com/user-attachments/assets/4077f8f1-68d1-4d09-a13f-e303450b9903" />
View page:
<img width="1911" height="970" alt="image" src="https://github.com/user-attachments/assets/388bb668-060b-417d-a6d7-1bc0b7dec4e1" />



## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


