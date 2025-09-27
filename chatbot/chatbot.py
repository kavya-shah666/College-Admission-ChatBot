# Simple Rule-Based Chatbot (College Enquiry)

print("Welcome to Gyanmanjari College Chatbot!")
print("Type 'exit' to end the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Chatbot: Thank you! Have a great day.")
        break
    elif "course" in user_input:
        print("Chatbot: We offer Diploma and Degree Engineering courses.")
    elif "admission" in user_input:
        print("Chatbot: Admissions are open! You can apply online on our website.")
    elif "fees" in user_input:
        print("Chatbot: The fees depend on the course. Please contact the admin office for details.")
    elif "contact" in user_input:
        print("Chatbot: You can contact us at +91-1234567890 or visit the campus office.")
    elif "location" in user_input:
        print("Chatbot: Our college is located in Bhavnagar, Gujarat.")
    else:
        print("Chatbot: Sorry, I don’t understand. Please ask about courses, admission, fees, or contact info.")
