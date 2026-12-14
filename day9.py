# # response headers=function as a special dictionary that contains extra info provided by the server when we make an http request
# import requests
# r=requests.get('https://api.github.com/')
# h=r.headers
# print(h)
# # accessing a specific header
# print(h['Content-Type'])

# import requests
# # Send get requests without auto-redirect
# r=requests.get('http://www.google.com/',allow_redirects=False)
# # check for redirection
# if r.status_code in {301,302}:
#     print (r.headers['Location'])
# else:
#     print("No redirection")

# # Example 3
# import requests
# # fetch data and parse if JSON
# r=requests.get('https://jsonplaceholder.typicode.com/posts')
# if 'application/json' in r.headers['Content-Type']:
#     print(r.json())
# else:
#     print("Not JSON.")

# Example 4
import requests
# send a get request to the website
r=requests.get('https://httpbin.org/cookies')
# check for set-cookie header
if 'Set-Cookie' in r.headers:
    print("Cookie from server:", r.headers['Set-Cookie'])
else:
    print("No cookie set")