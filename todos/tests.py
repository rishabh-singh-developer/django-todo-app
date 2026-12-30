
from django.test import TestCase
from django.urls import reverse
from .models import Task


class TodoAppTests(TestCase):

    def setUp(self):
        self.task = Task.objects.create(
            title="Learn Django"
        )

    def test_home_page(self):
        response = self.client.get(reverse("todo_home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Learn Django")

    def test_add_task(self):
        response = self.client.post(
            reverse("add_task"),
            {"title": "Build Todo App"}
        )

        self.assertRedirects(response, reverse("todo_home"))
        self.assertTrue(
            Task.objects.filter(title="Build Todo App").exists()
        )

    def test_complete_task(self):
        self.client.post(
            reverse("complete_task", args=[self.task.id])
        )

        self.task.refresh_from_db()

        self.assertTrue(self.task.is_completed)

    def test_delete_task(self):
        self.client.post(
            reverse("delete_task", args=[self.task.id])
        )

        self.assertFalse(
            Task.objects.filter(id=self.task.id).exists()
        )

    def test_edit_task(self):
        self.client.post(
            reverse("edit_task", args=[self.task.id]),
            {
                "title": "Learn Advanced Django",
                "description": "Practice backend development",
                "priority": "high",
                "due_date": "",
            }
        )

        self.task.refresh_from_db()

        self.assertEqual(
            self.task.title,
            "Learn Advanced Django"
        )
