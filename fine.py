from datetime import datetime


# Fine Calculation Function
def calculate_fine(return_date):

    today = datetime.now()

    return_date = datetime.strptime(return_date, "%Y-%m-%d")

    late_days = (today - return_date).days

    if late_days > 0:

        fine = late_days * 5

        return fine

    else:

        return 0