from agents import CBTAgent, ACTAgent


def display_result(result):
    print("\nAgent:", result["agent"])
    print("Status:", result["status"])
    print("Response:", result["response"])

    if result["status"] == "success":
        print("\nExercise:", result["exercise"]["name"])

        for number, step in enumerate(
            result["exercise"]["steps"], start=1
        ):
            print(f"{number}. {step}")

        print("\nFollow-up:", result["follow_up"])
        print("Note:", result["disclaimer"])


def main():
    cbt = CBTAgent()
    act = ACTAgent()

    print("COSC 490 - Project 5")
    print("CBT and ACT Agent Demonstration")

    user_message = input(
        "\nEnter a sample concern: "
    )

    print("\nChoose an agent:")
    print("1. CBT Agent")
    print("2. ACT Agent")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        result = cbt.respond(user_message)
    elif choice == "2":
        result = act.respond(user_message)
    else:
        print("Invalid choice. Enter 1 or 2.")
        return

    display_result(result)


if __name__ == "__main__":
    main()
