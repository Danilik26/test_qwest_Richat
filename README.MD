Hello inspector, I'll be brief.

PHASE TESTING INFORMATION: I don't know if it's just me or the situation in general, but my Stripe js scripts are extremely unstable.
More or less, the situation can be resolved with a good VPN, or a proxy if you have one.

The project is hosted on Yandex Cloud without using the container registry (there were attempts to deploy it through this system, but they were not particularly successful).

There are several ways to launch a project: either by cloning from GitHub or through Docker containers (if I publish them to Docker Hub).
If you're running it locally, you need to clone the project from Git, install all dependencies using the requirements.txt file, create a .env file in the project root (where manage.py is located),
and insert the variable values ​​as shown in the example.

If you run the project via Docker, you only need to create a .env file (in the example file, the variable names are separated by a section for running locally and a section for running in Docker).
In both cases, you will also need to select a database connection scheme in the project settings (settings.py) (which scheme is used for what purpose is indicated in the comments).


My personal comments on the project to myself: if the project were on a larger scale, I would move the python stripe logic to a separate file,
or even to a separate application, but due to the size, it is not necessary.

Also, in the views for adding an item to an order and creating a new order, it would have been possible to change from the standard Django views to the drf APIView,
but this was not done in order to avoid writing unnecessary code to check the user in drf.

Regarding the admin, I don't really know what could be added or customized there. The only thing I could do is add inline fields for the order and discount models with taxes
but this would violate the test task since it required both models to store the IDs of the related models.


In fact, the code was written in 2 days, from January 8th to January 10th, but unfortunately, attempts to release it via the Yandex Cloud Container Registry took too much time.
I'll finish here, I hope I've met your requirements.
(When writing the project, I used gemini, but not as a code generator, but as a helper for remembering how to use stripe; I haven't used it for a long time due to other tasks)
