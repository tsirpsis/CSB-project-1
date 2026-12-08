# A simple chat app
This application demonstrates six security flaws from OWASP Top 10 (2021) list.

## Application overview
The application is a simple chat platform.
* Users can log in and log out.
* Authenticated users can create a new thread or leave a message on another user's thread.
* Authenticated users can see and delete their own threads on their userpage.
* Users can search for a thread by its header.

## Prerequisites
* Python 3 installed.

## Installation
* Clone this repository.
* Create a virtual environment.
```
python -m venv venv
source venv/bin/activate
```
* Install dependencies.
```
pip install django
```
* Make migrations.
```
python manage.py migrate
```
* Create an admin account. You can create further test users in the admin panel.
```
python manage.py createsuperuser
```
## Test the application
* Start the application. It will open the website at `http://127.0.0.1:8000/chat/`.
```
python manage.py runserver
```
* Comment out the faulty lines and uncomment the lines with fixes to test them.
