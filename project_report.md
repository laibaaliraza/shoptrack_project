ShopTrack Project Report
1. Introduction

ShopTrack is a price tracking and web scraping project developed using Python and FastAPI. The main purpose of the project is to search for products, collect their information from online stores, and provide a basic system for tracking product prices.

The project also includes a database for storing tracked products and their price history. Prometheus and Grafana are used to monitor scraper activity and performance. Docker is used to run the application and monitoring services together.

2. Objectives

The main objectives of the ShopTrack project are:

Create a backend application using FastAPI.
Build a reusable web scraping system.
Search for products from online stores.
Store tracked product information in a database.
Maintain price history.
Add retry and timeout handling for HTTP requests.
Add Prometheus metrics for monitoring scraper activity.
Create Grafana dashboards for monitoring.
Use Docker to run the application and monitoring services.
Use Git and GitHub for version control.
3. Technologies Used

The main technologies and libraries used in the project are:

Python 3.10

FastAPI

HTTPX

BeautifulSoup

SQLModel

APScheduler

Prometheus

Grafana

Docker

Docker Compose

Git and GitHub

4. Project Requirements

The project requires Python and the required Python packages listed in requirements.txt.

A virtual environment was used during development so that the project dependencies could be installed separately from the system Python installation.

Docker was also used to run the application together with Prometheus and Grafana.

5. Project Setup

I created a Python virtual environment for the project and installed the required packages.

The project was developed in VS Code.

The application can be started locally using Uvicorn. Docker Compose was also configured so that the application, Prometheus, and Grafana can be started together.

The project was tested on Python 3.10.

6. Project Architecture

ShopTrack is divided into different parts so that each part of the project has its own responsibility.

The main application is built using FastAPI. It handles API requests and connects the different components of the project.

The HTTP client is responsible for sending requests to websites. I used HTTPX for asynchronous requests. The client also handles timeout, retry, and error handling.

The scraper section contains the code for extracting product information from websites. Currently, I have implemented the DemoStore scraper as the main example.

The ScraperManager is responsible for managing the available scrapers. When a user searches for a product, the manager sends the search request to the available scrapers and combines their results.

The database section contains the models for products that users want to track and their price history.

The scheduler is used to run price checking periodically. The notification service is separated so that notifications can be added without changing the scraper code.

Prometheus and Grafana are used for monitoring the application and scraper performance.

7. Web Scraping

The main purpose of ShopTrack is to search for products and track their prices.

For the scraping part, I created a DemoStore scraper. It receives a search query, creates the search URL, sends a request using the HTTP client, and then parses the response.

The product information is stored in a common product model. The information includes the product name, URL, price, currency, and source.

I also created a base scraper structure so that other shopping websites can be added later without changing the whole application.

8. HTTP Client

I created a separate HTTP client in app/http/client.py.

I used httpx.AsyncClient because the project uses asynchronous FastAPI functions.

The HTTP client handles HTTP requests, request timeout, User-Agent, retry handling, error handling, and scraper metrics.

The scraper name is also passed to the client. This allows me to see which scraper generated a particular request in Prometheus.

9. Retry and Backoff

I added retry functionality to make the scraper more reliable.

If a request fails because of a temporary problem, the application can try the request again instead of immediately stopping.

I also used exponential backoff. This means that the waiting time between retries increases after each failed attempt.

This is useful because websites and network connections can sometimes have temporary errors.

10. Timeout

A timeout has been added to the HTTP client so that the application does not wait forever for a website response.

The timeout value is taken from the application settings instead of being written directly in different places.

This makes it easier to change the timeout later if required.

11. Database

I used SQLModel for the database models.

There are two main models in the project: TrackedProduct and PriceHistory.

The TrackedProduct model stores the products that need to be monitored. It contains information such as the product URL, user email, desired price, last price, last checked time, and source.

The PriceHistory model stores previous prices of the tracked products. It contains the product ID, price, currency, and timestamp.

This allows the application to keep a record of how the price of a product changes over time.

12. Price Tracking

The price tracking feature is designed to check the current price of a tracked product and compare it with the previous price.

When a product is checked, its latest price can be stored as the last price and a new record can be added to the price history.

If the current price reaches the user's desired price or decreases significantly, the notification service can be used to notify the user.

13. Scheduler

I created a scheduler in app/scheduler.py using APScheduler.

The purpose of the scheduler is to automatically run price checking at regular intervals instead of requiring the user to check prices manually.

The scheduler is configured to run the price checking job periodically.

The planned process is to get the tracked products, scrape their latest prices, compare the prices, update the database, save the price history, and send a notification when the required condition is reached.

14. Notification Service

I created a separate notification service for the project.

The purpose of this service is to handle notifications when the price of a tracked product reaches the required price.

Keeping notifications in a separate service makes it easier to add different notification methods in the future, such as email or other messaging services.

15. FastAPI

The main FastAPI application is present in app/main.py.

I added the API router to the main application so that the routes can be accessed through FastAPI.

The project contains a search endpoint that accepts a product query.

For example, /search?q=laptop.

The query is sent to the ScraperManager, which runs the available scraper and returns the product results.

I also created a health endpoint at /health.

It returns the status of the application.

16. Prometheus Monitoring

I added Prometheus monitoring to the project using the prometheus-client package.

The FastAPI application provides a /metrics endpoint.

This endpoint exposes the metrics generated by the application so that Prometheus can collect them.

The custom metrics I added are:

scraper_requests_total

This counts the total number of scraper requests.

scraper_errors_total

This counts errors that occur during scraper requests.

scraper_duration_seconds

This measures how long scraper requests take.

scraper_active_requests

This shows the number of scraper requests that are currently active.

17. Testing the Metrics

I tested the /metrics endpoint after running the application.

The endpoint successfully showed the custom scraper metrics.

For example, it showed scraper_requests_total{scraper="demostore"}.

It also showed the scraper duration histogram and the active scraper requests metric.

This confirmed that the metrics were being updated when the DemoStore scraper was used.

18. Grafana

I connected Grafana with Prometheus so that the scraper metrics could be displayed visually.

I created three dashboards for the project.

The first dashboard is for scraper_requests_total. It shows the number of requests made by the scraper.

The second dashboard is for scraper_active_requests. It shows the number of active scraper requests.

The third dashboard is for scraper_duration_seconds. It shows the time taken by scraper requests.

These dashboards make it easier to monitor the scraper instead of checking the raw Prometheus output every time.

19. Docker

I used Docker to run the project.

The application uses Python 3.10 in the Docker image.

Docker Compose is used to run the ShopTrack application, Prometheus, and Grafana together.

The main command I used to start the project was docker compose up --build -d.

I checked the running containers using docker compose ps.

The containers for ShopTrack, Prometheus, and Grafana were successfully started.

20. Prometheus Configuration

I created a Prometheus configuration file inside the monitoring folder.

The configuration tells Prometheus where the ShopTrack application's metrics endpoint is located.

The ShopTrack application exposes its metrics at /metrics, and Prometheus collects these metrics periodically.

After configuring this, the Prometheus target was shown as UP and the custom scraper metrics were available for querying.

21. Testing

I tested different parts of the application during development.

I tested the FastAPI application using the browser and FastAPI documentation.

I tested the health endpoint to make sure the application was running.

I tested the search endpoint with a product query.

I also opened the /metrics endpoint and checked that the custom Prometheus metrics were being generated.

After that, I checked Prometheus and created Grafana dashboards using the scraper metrics.

I also tested the Docker setup using Docker Compose.

22. Error Handling

Error handling was added to the HTTP client and API routes.

If a scraper request fails, the error is recorded using the Prometheus error counter.

The HTTP client can retry temporary failures according to the configured retry settings.

The API route also handles unexpected errors and returns an appropriate HTTP error response.

This helps prevent a single failed request from completely stopping the application.

23. Project Structure

The main project structure is:

shoptrack/

app/

api/

core/

db/

http/

models/

scrapers/

services/

scheduler.py

main.py

monitoring/

prometheus.yml

Dockerfile

docker-compose.yml

requirements.txt

.gitignore

README.md

Each folder has a separate purpose. This makes the project easier to understand and maintain.

24. Git and GitHub

I used Git for version control.

First, I initialized Git in the project folder using git init.

I created a .gitignore file so that unnecessary files such as the virtual environment, VS Code files, and the local database are not uploaded.

After adding the project files, I created the first commit using git add . and git commit -m "Added shoptrack project".

I also connected the local project to my GitHub repository so that the project can be pushed and maintained remotely.

25. Problems Faced During Development

During the development of the project, I faced several issues.

One issue was that SQLModel was installed outside the virtual environment, which caused VS Code and Python to show that SQLModel could not be found. I fixed this by installing the package in the correct virtual environment.

Another issue was related to Docker dependencies. The Docker container initially failed because some required packages were not present in requirements.txt. I added the missing dependencies and rebuilt the Docker image.

I also faced a port conflict with Grafana because port 3000 was already being used by another Grafana container. I changed the host port so that the new Grafana container could run.

Another issue was configuring Prometheus correctly to collect metrics from the ShopTrack application. I checked the /metrics endpoint, Prometheus target status, and finally confirmed that the custom scraper metrics were being collected.

These problems helped me understand Docker, virtual environments, Prometheus configuration, and debugging better.

26. Future Improvements

There are still several things that can be improved in the future.

More shopping websites can be added by creating additional scraper classes.

User authentication can be added so different users can have their own tracked products.

More notification methods can be added, such as email notifications.

A proper production database such as PostgreSQL can be used instead of the local database.

A frontend can also be added where users can search for products, add products to their tracking list, and view price history.

The project can also be deployed to a cloud server so that price checking can continue even when the developer's local computer is turned off.

27. Conclusion

ShopTrack is a price tracking project that combines web scraping, FastAPI, database storage, monitoring, and Docker.

During this project, I worked on asynchronous HTTP requests, scraping, retry and timeout handling, database models, scheduled tasks, Prometheus metrics, Grafana dashboards, Docker, and Git.

The monitoring part of the project was successfully tested. The /metrics endpoint shows the custom scraper metrics, Prometheus collects them, and Grafana displays them through dashboards.

The project gave me practical experience in building a backend application and also helped me understand how monitoring and deployment tools such as Prometheus, Grafana, Docker, and Git are used in a real project.

Overall, ShopTrack provides a basic working foundation for a price-tracking system and can be extended further with more websites, users, notifications, and a frontend.