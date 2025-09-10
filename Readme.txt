1 - Install Python
2 - Create python virtual environment to easily handle dependencies of each projects
3 - Activate virtual environment in your terminal
4 - Run "pip install -r .\requirements.txt"
5 - python manage.py makemigrations
5 - python manage.py makemigrations django_app
6 - python manage.py migrate 
7 - python manage.py createsuperuser
8 - fill details to create superuser
9 - python manage.py runserver
10 - open "http://127.0.0.1:8000/" or To view admin dashboard login at "http://127.0.0.1:8000/admin/"
11 - (remove git link from the cloned repository by removing .git folder in project directory)

Important commands
python manage.py createsuperuser

database commands-
python manage.py makemigrations or python manage.py makemigrations <app_name>
python manage.py migrate 


python manage.py runserver

pip commands 
pip install <dependency_name>
pip install -r .\requirements.txt
pip freeze > requirements.txt  