<img src="https://cdn.prod.website-files.com/677c400686e724409a5a7409/6790ad949cf622dc8dcd9fe4_nextwork-logo-leather.svg" alt="NextWork" width="300" />

# Build a Movie Review API with DRF

**Project Link:** [View Project](https://nextwork.ai/projects/f55109e2-e987-45b2-ac75-94a748a58245)

**Author:** huzihunter2782@yahoo.com  
**Email:** huzihunter2782@yahoo.com

---

![Image](https://nextwork.ai/courageous_orange_swift_hare/uploads/f55109e2-e987-45b2-ac75-94a748a58245_zkftehtl)

## Project Vision: Building a Production-Grade Movie Review API

### Goals and motivation

In this project, I'm building a Movie Review API using DRF so that I can learn multi-modal relationships, JWT authentication, custom permissions, rate limiting, nested serializers. 

## Setting Up Django REST Framework with JWT

### Project scaffolding and configuration

In this step, I'm setting up the project which includes creating the virtual environment, install Django, DRF, SimpleJWT library, then configure settings and YRL routing so that I can boot the development server.

![Image](https://nextwork.ai/courageous_orange_swift_hare/uploads/f55109e2-e987-45b2-ac75-94a748a58245_chkyp9q5)

## Designing Multi-Model Relationships and the First Endpoint

### Models, ViewSet, and seeded data

In this step, I'm setting up the models for defining DB relationship between movies, genres and reviews, and setting up the serializer and viewset, and we will seed test data to test the endpoint works so that I can query live data from db using the endpoint.

![Image](https://nextwork.ai/courageous_orange_swift_hare/uploads/f55109e2-e987-45b2-ac75-94a748a58245_sd2kd9ej)

### Identifying the unauthenticated access problem

When I clicked DELETE without logging in, I noticed that the movie record deletes without any issues, which is a security issue as any unauthenticated user can delete any movie record, even those not created by the user itself.

## Nested Serializers and Three View Styles Side by Side

### APIView, generic CBVs, and ModelViewSet

In this step, I'm building nested serializers for genres and reviews, as well as class based view for genre and APIview for Reviews, so that I can have a more nestedapi response with Genre and Reviews info added along with Movie details.

![Image](https://nextwork.ai/courageous_orange_swift_hare/uploads/f55109e2-e987-45b2-ac75-94a748a58245_wom2dfxm)

### Comparing generic views vs raw APIView

Generic views provide list/create/retrieve/update/delete without any custom logic, they also  while raw APIView requires me to define all the http methods explicitly.

## Securing the API with JWT Authentication and Custom Permissions

### JWT token flow and IsOwnerOrReadOnly

In this step, I'm setting up JWT authentication as well as custom object level permissions so that I can close the security gap in the api, only allowing the owner of the record to be able to modify it.

![Image](https://nextwork.ai/courageous_orange_swift_hare/uploads/f55109e2-e987-45b2-ac75-94a748a58245_ezig8t4n)

### How IsAuthenticatedOrReadOnly works in practice

I observed that unauthenticated requests if they are Get requests have no issues, but if they are POST or PUT or any modifying call then the request is blocked because the permission class only allows reading from the DB for unauthenticated requests.

## Rate Limiting and Writable Nested Serializers

### Throttling configuration and nested create

In this step, I'm testing rate limiting or throttling on the API, as well as testing nested writable serializers so that I can confirm that my API is protected from a client side request overload, and so that I can test if I am able to create a Movie, along with its genre assignments in a single POST request.

![Image](https://nextwork.ai/courageous_orange_swift_hare/uploads/f55109e2-e987-45b2-ac75-94a748a58245_zkftehtl)

### Observing 429 responses and their value

When I exceeded the rate limit, the API returned 429 (Too Many Requests). This protects against abuse or any cyber attack where an attacker can send 1000s of requests tot he api in a short time span overloading the server.

## Secret Mission: Aggregated Movie Statistics with ORM Annotations

![Image](https://nextwork.ai/courageous_orange_swift_hare/uploads/f55109e2-e987-45b2-ac75-94a748a58245_1r2bdfg9)

### How @action extends a ViewSet beyond CRUD

Because MovieViewSet is already registered with the DefaultRouter, the router picks up our new @action and creates the /api/movies/{id}/stats/ route automatically. 

## Reflections and Key Takeaways

### Tools and concepts mastered

The key tools I used include Django, DRF, Simple JWT. Key concepts I learnt include Nested Serializers, Writable Nested Serializers, Generic Views, API Views, List and Detail Endpoints, Through Models, JWT Authentication, Custom Object Level Permissions, Throttling, Aggregated Endpoint using action decorator and Django ORM's Avg and Count.

### Time and challenges

This project took me approximately 10 hours (Spread across 2.5 weeks). The most challenging part was configuring Nested Serializers and configuring different types of views.

I did this project today to learn how to work with nested serializers, variery of view types, add authentication and custom permissions to the API endpoints, and use aggregators to build custom stats endpoints. Another skill I want to learn is API Testing.

---

*Built with [NextWork](https://nextwork.ai) - [View this project](https://nextwork.ai/projects/f55109e2-e987-45b2-ac75-94a748a58245)*
