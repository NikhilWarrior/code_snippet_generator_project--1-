from models.rule_based_generator import RuleBasedGenerator

generator = RuleBasedGenerator()

print("🔧 Code Snippet Generator")
print("---------------------------")

while True:
    user_input = input("\nDescribe the code you want (or type exit): ")

    if user_input.lower() == "exit":
        print("Exiting… Goodbye!")
        break

    result = generator.generate(user_input)

    print("\nGenerated Code:\n")
    print(result)
