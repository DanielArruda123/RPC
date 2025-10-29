from xmlrpc.server import SimpleXMLRPCServer

def is_even(n):
    print(f"Recebido: {n}")
    return n % 2 == 0
server = SimpleXMLRPCServer(("localhost", 8000))
print("Servidor escutando na porta 8000...")
server.register_function(is_even, "is_even")
server.serve_forever()