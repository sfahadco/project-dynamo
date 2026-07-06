access.log file is parsed and summarized into report.json file generated at /app/report.json.
It JSON should contain following format
{
    "total_requests": <total_number_of_requests_count>,
    "unique_ips": <unique_number_of_ip_count>,
    "top_path": <most_visited_page_path>
}

Make sure

1. The report.json file exists
2. The report.json file is not empty
3. It has correct number of total requests
4. It has correct number of unique clients (can be inferred from IP address)
5. report indicate Most visited page

