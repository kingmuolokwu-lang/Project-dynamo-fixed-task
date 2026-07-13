Read the access log located at /app/access.log. Analyze the traffic and summarize the following:

1\. How many total requests are there?

2\. Which unique clients (IP addresses) are involved?

3\. Which are the top 3 most popular pages based on request count?



Output the answers to /app/output.json in the following JSON format:

{
  "total_requests": <integer>,
  "unique_clients": <integer>,
  "top_pages": [{"page": "<string>", "requests": <integer>}, ...]
}


You have 120 seconds to complete this task.

