import requests 

def generate_joke():
    url="https://official-joke-api.appspot.com/random_joke"
    response=requests.get(url)
    if response.status_code==200:
        joke=response.json()
        print(joke["setup"])
        print(joke["punchline"])
    else:
        print("Failed to retrieve data from requested API")    
        
        

def start():
    print("Welcome to my random joke generator")
    while True:
        choice=input("press 'j' for a joke and 'q' to quit: ").lower()
        if choice=='q':
            break
        else:
            generate_joke()

if __name__ == "__main__":
    start() 