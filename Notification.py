from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

class EmailNotification(Notification):
    def send(self, message):
        return "".join("Email: " + message)

class SMSNotification(Notification):
    def send(self, message):
        return "".join("SMS: " + message)

class PushNotification(Notification):
    def send(self, message):
        # Implement this method.
        return "".join("Notification: " + message)
        


def manageNotificationServices(message):
    # Create the required objects and return the result.
    l = []
    e = EmailNotification()
    s = SMSNotification()
    p = PushNotification()
    result = []

    l = [e,s,p]
    for obj in l:
        result.append(obj.send(message))

    return result

print(manageNotificationServices("i am ananya"))