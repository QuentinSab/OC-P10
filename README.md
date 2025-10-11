# OC-P10

This project is an API built with Django REST Framework to report and track technical issues that will serve other front-end applications.  
Users can create projects, add contributors, track issues, and comment on them. 

## Requirements

- Python3
- pip or pipenv
- A recent web browser

## Setup

### 1. Clone the project repository

Open your terminal and clone the project repository using the following command:

    git clone https://github.com/QuentinSab/OC-P10.git

Then move in the project directory with :

	cd .\OC-P10\

### 2.1 Installation with pip

#### 1. Create a virtual environment

To create a virtual environment for the API, use:

On Windows:

	python -m venv env

On macOS/Linux:

    python3 -m venv env

#### 2. Activate the virtual environment

To activate the virtual environment, use:

On Windows:

    env\Scripts\activate

On macOS/Linux:

    source env/bin/activate

#### 3. Install dependencies

With the virtual environment activated, install the required packages listed in requirements.txt using the following command:

    pip install -r requirements.txt

### 2.2 Installation with pipenv

#### 1. Create a virtual environment

To create a virtual environment with all dependencies, use:

    pipenv install

#### 2. Activate the virtual environment

To activate the virtual environment, use:

    pipenv shell

### 3. Apply database migrations

Move in the application directory with :

	cd .\softdesk_support\

Run the following command to apply migrations:

    python manage.py migrate

## Usage

### 1. Activate the virtual environment

If the virtual environment is not already activated, use this command in the project directory:

With pip :

On Windows:

    env\Scripts\activate

On macOS/Linux:

    source env/bin/activate

With pipenv :

    pipenv shell

### 2. Start the server

Move in the application directory with :

	cd .\softdesk_support\

And launch the server with :

    python manage.py runserver

### 3. Open the web interface

On an internet browser, go to the address :

	http://127.0.0.1:8000

### 4. Endpoints list

The project includes a Postman collection named "Softdesk_postman_collection".

#### Users

    GET/POST /api/users/
    GET/PUT/PATCH/DELETE /api/users/{user_id}/

#### Projects

    GET/POST /api/projects/
    GET/PUT/PATCH/DELETE /api/projects/{project_id}/

    GET/POST /api/projects/{project_id}/contributors/
    GET/PUT/PATCH/DELETE /api/projects/{project_id}/contributors/{contributor_id}/

    GET/POST /api/projects/{project_id}/issues/
    GET/PUT/PATCH/DELETE /api/projects/{project_id}/issues/{issue_id}/

    GET/POST /api/projects/{project_id}/issues/{issue_id}/comments/
    GET/PUT/PATCH/DELETE /api/projects/{project_id}/issues/{issue_id}/comments/{comment_uuid}/

#### Contributors

    GET/POST /api/contributors/
    GET/PUT/PATCH/DELETE /api/contributors/{contributor_id}/

#### Issues

    GET/POST /api/issues/
    GET/PUT/PATCH/DELETE /api/issues/{issue_id}/

#### Comments

    GET/POST /api/comments/
    GET/PUT/PATCH/DELETE /api/comments/{comment_uuid}/

### 5. Administration interface

You can create an admin user with :

    python manage.py createsuperuser

And access administration interface at the following address :

    http://127.0.0.1:8000/admin/

And use the administrator credentials.