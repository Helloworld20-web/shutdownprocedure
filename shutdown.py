def shutdown(shutdownquestionmark):
    if (shutdownquestionmark == "yes" or shutdownquestionmark == "Yes"):
        return print("\nShuting down")
    
    elif(shutdownquestionmark == "No" or shutdownquestionmark == "no"):
        return print("\nOk")
    
    else:
        return print("\nWhat")
    
shutdownquestionmark = input("Do you want to shut down?: ")

shutdown(shutdownquestionmark)