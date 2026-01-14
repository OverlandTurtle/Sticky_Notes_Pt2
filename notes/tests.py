from django.test import TestCase
from django.urls import reverse
from .models import Note


# Create your tests here.
class NoteModelTest(TestCase):
    """
    Test for Note model
    - Correct Title saved
    - Correct Content saved
    """

    def setUp(self):
        # create a test note object
        Note.objects.create(title='Test Note', content='This is a test note.')

    def test_note_has_title(self):
        # Test that a Post object has the expected title
        note = Note.objects.get(id=1)
        self.assertEqual(note.title, 'Test Note')

    def test_note_has_content(self):
        # Test that a Post object has the expected content
        note = Note.objects.get(id=1)
        self.assertEqual(note.content, 'This is a test note.')


class NoteViewTest(TestCase):
    """
    Test for note views.
    - List view shows note title.
    - Detail view shows title and content.
    - Create view adds a note
    - Update view edits note content
    - Delete view removes a note
    """
    def setUp(self):
        self.note = Note.objects.create(
            title='Existing Note',
            content='This note content exists.'
        )

    def test_note_list_view(self):
        response = self.client.get(reverse('note_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Existing Note')

    def test_note_detail_view(self):
        response = self.client.get(reverse('note_detail', args=[self.note.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Existing Note')
        self.assertContains(response, 'This note content exists.')

    def test_note_create_view_and_redirect(self):
        response = self.client.post(
            reverse('note_create'),
            {'title': 'New Note', 'content': 'New Content'}
            )

        self.assertRedirects(response, reverse("note_list"))
        self.assertTrue(
            Note.objects.filter(
                title='New Note', content='New Content'
            ).exists()
        )

    def test_note_update_view_and_redirect(self):
        original_title = self.note.title

        response = self.client.post(
            reverse('note_update', args=[self.note.pk]),
            {'title': original_title, 'content': 'Updated Content'}
            )

        self.assertRedirects(response, reverse("note_list"))
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, original_title)
        self.assertEqual(self.note.content, 'Updated Content')

    def test_note_delete_and_redirect(self):
        response = self.client.get(reverse('note_delete', args=[self.note.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Note.objects.filter(pk=self.note.pk).exists())

        response = self.client.post(reverse('note_delete', args=[self.note.pk]))
        self.assertRedirects(response, reverse('note_list'))
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())
