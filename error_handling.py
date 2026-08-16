import requests
# url = "https://jsonplaceholder.typicode.com/posts"
url ="https://jsonplaceholder.typicode.com/nonexistent_endpoint"
try:
    response = requests.get(url, timeout=5) # send request to sever with timeout

    #check HTTP request status error
    response.raise_for_status()

    # if status code is 200k parse and print the json
    data = response.json()
    print("request successful")
    print("Data",data)

     # when server doesnot respond with 200k 
except requests.Exception.HTTPError as http_err:
    print(f"HTTP error occurred: {http_err} (Status Code: {response.status_code})")

    #when request fail to reach the server( ex.internet issue or dns failure or refused connection)
except requests.exceptions.ConnectionError:
    print("Network error: Could not connect to the server. Check your internet.")

    #server takes longer time to respond than limit of specific timeout
except requests.exceptions.Timeout:
    print("The request timed out. Server took too long to respond.")

  #The parent/catch-all exception that captures any other unexpected requests-related error not caught by the blocks above.
except requests.exceptions.RequestException as err:
    print(f"An unexpected error occurred: {err}")