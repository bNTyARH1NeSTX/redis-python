from app.infra.networking.server import RedisServer
def main():
    print("Logs from your program will appear here!")
    
    server = RedisServer("localhost",6379)
    server.run()
    

if __name__ == "__main__":
    main()    