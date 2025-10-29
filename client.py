import xmlrpc.client

proxy =xmlrpc.client.ServerProxy("http://localhost:8000/")
print("3 é par?", proxy.is_even(3))
print("100 é par?", proxy.is_even(100))