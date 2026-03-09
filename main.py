import utils
import config

def main():
    print("App:", config.APP_NAME)
    print(utils.greet("Team"))

if __name__ == "__main__":
    main()