def collect_intake():
    print("AI Counseling Support - Classroom Prototype")
    print("This does not replace professional mental health care.")
    print("Use fictional information for this demo.\n")

    while True:
        message = input("What would you like support with? ").strip()

        if message:
            break

        print("Please enter a message.")

    return {"message": message}


if __name__ == "__main__":
    intake = collect_intake()
    print("\nCollected information:", intake)

    #intake Collects information and passes it to other agents 