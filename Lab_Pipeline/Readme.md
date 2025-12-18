The project showcases a very small and simple pipeline, using ApacheKafka for a persistent queue, multiple producers and multiple consumers.

The clients dir holds the producers service. It is a single service that asynchronously sends messages to the Kafka Queue. It simulates multiple stand alone producer services.





The consumers dir holds the...consumers services. Each consumer service lives on it's own, pulls from the Kafka Queue and subsequently "analyzes" the data.





The communication\_utils\_dir is implemented as a stand alone library that is used by both of the abovementioned sources.





This is a very simple and basic project.
It could grow substantially, for example, we could push some metadata to a PostgreSQL database via SQLAlchemy as soon as we complete a work entry. We could also notify a general management system that will update a supposed Back End and graphically provide the user with the information that the task is complete, as well as with a graphical representation of the results, potentially.
We could also dockerize each service, set up Ansible installation pipelines and package everything nicely into a vagrant file to set up the whole infrastructure (each service running on it's own VM, under a lonely docker instance) with the click of a button.
Not forgetting the tests and the obligatory testing pipeline.





All of this is beyond the scope of this example and will most likely come into fruition whenever the author deems fit.

N.B. Do not dwell on and overthink this implementation. It was written after a long workday, in the middle of the night, for the shortest amount possible.





