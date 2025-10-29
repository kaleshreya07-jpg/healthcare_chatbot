def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! Welcome to MediBot — your hospital assistant. How can I help you today?"

    elif "appointment" in user_input:
        return "You can book an appointment by providing the patient's name, preferred doctor, and date."

    elif "doctor" in user_input:
        return "We have specialized doctors in fields like Cardiology, Neurology, Pediatrics, and Orthopedics."

    elif "timing" in user_input or "hours" in user_input:
        return "Our hospital is open 24/7, but outpatient departments operate from 9 AM to 6 PM."

    elif "emergency" in user_input:
        return "In case of emergency, please visit the Emergency Department immediately or call 108."

    elif "location" in user_input or "address" in user_input:
        return "We are located at 123 HealthCare Avenue, near City Center, Pune."

    elif "contact" in user_input or "phone" in user_input:
        return "You can contact us at +91 98765 43210 or email us at info@medihospital.com."

    elif "services" in user_input:
        return "We offer general consultation, diagnostics, surgery, pharmacy, and emergency care services."

    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Wishing you good health!"

    else:
        return "I'm not sure I understand that. Could you please provide more details?"
