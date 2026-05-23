def predict_fan_speed(temp, students):

    if temp > 32 or students > 35:
        return "HIGH"

    elif temp > 26 or students > 20:
        return "MEDIUM"

    else:
        return "LOW"