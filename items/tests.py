from django.test import TestCase


class ItemDetailViewTests(TestCase):
    def test_detail_displays_item_id(self):
        response = self.client.get('/items/5/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<h1>Item number 5</h1>')

    def test_non_integer_item_id_returns_not_found(self):
        response = self.client.get('/items/abc/')

        self.assertEqual(response.status_code, 404)
