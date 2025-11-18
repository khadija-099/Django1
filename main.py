def main():
    print("Hello from django-project!")


if __name__ == "__main__":
    main()


# uv add django
# uv run django-admin --version
# uv run django-admin startproject mysite
# cd mysite
# uv run python manage.py runserver
# an addresson the internet that just refers to my local computer im loking at  ryt now so only i can access not anyone else on the internet
# 8000 is a port number it just refers to what type of service is being run and u might have multiple different internet services running on different ports in this case our django app is running on port 8000



# uv run python manage.py startapp hello
# go to settings.py ->  add the app into the Installed_apps
# phir view.py ma function likhna 
# then make a file named urls.py in hello app and within this write url_patterns = []
# then go to mysite project -> urls.pt -> path("hello/", include("hello.urls")) also from django.urls import path, include


# urls.py → URL mapping (route kis view ko call karega)
# views.py → Logic (variables, data fetch, condition, etc.)
# templates/ → HTML + Django template language (variables, conditions, loops)
# static/ → CSS, JS, Images (unchanging files)

# django ma templates variables accept krtay hain -> {{ }}
# conditions/loops bh likh sktay ho {% if %}, {% for %}
# request = http request object ha jo user k browser se ata hasattr
# {"name": name.capitalize()} -> context dictionary

# context-> vo data jo hm backend(views) se template(html file) ko bhejtay hain
