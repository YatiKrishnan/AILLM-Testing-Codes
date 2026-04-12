def retriever_context(query):
    return[
        "ATM pin can be reset using ATM maching",
        "You can also reset ATM pin via internet banking."
        "You can change by visiting bank"
    ]
    
def retriever_context_multi(query):
    return [
        "ATM PIN can be reset using an ATM machine by selecting PIN change option.",
        "ATM PIN can also be reset through internet banking using OTP verification.",
        "Registered mobile number is required for OTP authentication.",
        "ATM PIN reset is free of cost.",
        "If ATM card is lost, it should be blocked immediately and a new card requested."
    ]