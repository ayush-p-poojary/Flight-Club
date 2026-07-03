import smtplib

MY_EMAIL = "ayushppoojary@gmail.com"
PASSWORD = "nazlenaihcypxjwp"

class NotificationManager:

    def send_email(self, message):

        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(MY_EMAIL, PASSWORD)

            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs=MY_EMAIL,
                msg=f"Subject:Flight Deal!\n\n{message}"
            )