'''Python will care, one object what will do instead of object type'''
class email:
    def send(self):
        print("Email Sent!")

class sms:
    def send(self):
        print("Sms Sent!")

def notify(service):
    service.send()

notify(email())
notify(sms())