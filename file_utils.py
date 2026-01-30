from datetime import datetime
from typing import Any
class Notification:

     def __init__(self, id: int, user_id: str, message: str, send_at: str, priority: str) -> None:
         self.id: int = id
         self.user_id: str = user_id
         self.message: str = message
         self.send_at: str = send_at
         self.priority: str = priority


def send_notification(user_id: str, message: str) -> None:
    print(f"INFO: Sending notification to user_id='{user_id}': '{message}'")

class Scheduler:

    def __init__(self) -> None:
        self.storage_notification: list[dict[str, Any]] = []

    def __send_notification(self, user_id: str, message: str) -> None:
        send_notification(user_id, message)

    def schedule(self, notification: dict[str, Any]):
        self.storage_notification.append(notification)


    def run_pending(self) -> None:
        now = datetime.now()
        if not self.storage_notification:
            print('Нет уведомлений')
            return

        for notification in self.storage_notification:
            send_time = datetime.fromisoformat(notification['send_at'])
            if now >= send_time:
                self.__send_notification(notification['user_id'], notification['message'])
