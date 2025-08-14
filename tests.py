import unittest
import os
from app import app, db
from models import Donor, Donation, Log

class TestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app = app.test_client()
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_index(self):
        response = self.app.get('/', follow_redirects=True)
        self.assertEqual(response.status_code, 200)

    def test_donor_crud(self):
        # Create
        response = self.app.post('/donors/add', data=dict(
            donor_name='Test Donor',
            village_town='Test Village',
            phone_no='1234567890',
            whatsapp_no='1234567890',
            email='test@example.com',
            district='Test District',
            area_code='123'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Test Donor', response.data)

        # Read
        response = self.app.get('/donors')
        self.assertIn(b'Test Donor', response.data)

        # Update
        response = self.app.post('/donors/edit/1', data=dict(
            donor_name='Updated Donor',
            village_town='Updated Village',
            phone_no='0987654321',
            whatsapp_no='0987654321',
            email='updated@example.com',
            district='Updated District',
            area_code='321'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Updated Donor', response.data)

        # Delete
        response = self.app.get('/donors/delete/1', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b'Updated Donor', response.data)

if __name__ == '__main__':
    unittest.main()
