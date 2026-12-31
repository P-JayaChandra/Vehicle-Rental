import unittest
from core.notifications import NotificationQueue

class EdgeCoreNotificationsTests(unittest.TestCase):
    def test_unread_isolated_by_recipient(self):
        q = NotificationQueue()
        self.assertEqual(q.unread("nobody@example.com"), [])
        n = q.enqueue("u1@example.com", "Sub", "Body")
        self.assertEqual(q.unread("u2@example.com"), [])
        self.assertEqual(len(q.unread("u1@example.com")), 1)
        q.mark_read(n)
        self.assertEqual(q.unread("u1@example.com"), [])
