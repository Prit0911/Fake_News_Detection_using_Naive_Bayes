Fake News Detection using Django

It is a web application which detects whether the entered news is real or fake using Naive Bayes Classifier with TF-IDF vectorization.

Dataset: You can download it from the kaggle.


Technologies that been used:
django -> used as a backend technology
sklearn, joblib -> used to train model and dump the model respectively.
html -> used as a frontend technology
css -> used to make pages more attractive
javascript -> used to add animation or functions


How to create project:
django startproject projectName


Then create a app using below syntax:
python manage.py startapp appname


Now in app follow further steps: 
First register your app in settings.py file
-> INSTALLED_APPS = [
    'appname',
]

Create urls.py in app
Add urls.py url into main urls.py file
-> path('',include("FakeNewsDetector.urls"))

Add path of templates folder into settings.py file 
-> 
TEMPLATES = [
    {
        'DIRS': [os.path.join(BASE_DIR,'templates')],
    },
]


How to run project:
python manage.py runserver


