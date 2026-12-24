# Design URL

## Functional Requirements

1. Convert long url to short url
2. Decode short url to original url

<br>

## Non-functional Requirements

1. Low latency
2. Large Scale
3. High availability

<br>

## Data Entities

User, Original url, Short url

<br>

## API

// shorten a url

POST /urls -> shortUrl{
    originalUrl,
    expirationTime
}

// redirection

GET {shortUrl} -> Redirect to originalUrl

<br>

## HLD

![url_diagram](./images/url_image.png)








