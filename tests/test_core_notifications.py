import unittest

from core.notifications import NotificationQueue


class CoreNotificationsTests(unittest.TestCase):
    def test_enqueue_unread_and_mark_read(self):
        queue = NotificationQueue()
        n1 = queue.enqueue("a@example.com", "Booking Confirmed", "Your car is ready.")
        queue.enqueue("b@example.com", "Reminder", "Return tomorrow.")
        self.assertEqual(len(queue.unread("a@example.com")), 1)
        self.assertEqual(n1.channel, "in-app")
        queue.mark_read(n1)
        self.assertEqual(len(queue.unread("a@example.com")), 0)


if __name__ == "__main__":
    unittest.main()
