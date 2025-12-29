def create_agent(name, age):
    def agent():
        print(f'Hello, {name}! You are {age} years old.')
    return agent

if __name__ == "__main__":
    name = input('What is your name? ')
    age = input('What is your age? ')
    agent = create_agent(name, age)
    agent()