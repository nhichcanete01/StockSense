from django.test import TestCase


class ItemDetailViewTests(TestCase):
    def test_detail_displays_item_id(self):
        response = self.client.get('/items/5/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<h1>Item number 5</h1>')

    def test_non_integer_item_id_returns_not_found(self):
        response = self.client.get('/items/abc/')

        self.assertEqual(response.status_code, 404)


class ContactViewTests(TestCase):
    def test_contact_displays_all_group_members_and_emails(self):
        response = self.client.get('/contact/')

        self.assertEqual(response.status_code, 200)
        members = (
            ("Renz Andrei Lim", "Mrlim@tip.edu.ph"),
            ("Denmark Clacio", "Mdlclacio@tip.edu.ph"),
            ("Kiel Jerbi Galicia", "Mkjgalicia@tip.edu.ph"),
            ("Nelo Castillo", "Mncastillo@tip.edu.ph"),
            ("Nhich Canete", "mnkcanete@tip.edu.ph"),
        )
        for name, email in members:
            self.assertContains(response, name)
            self.assertContains(response, f'mailto:{email}')
