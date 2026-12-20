from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from app.models import Disease, Remedy, DoshaTest, Contact


class AuthenticationTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com',
            first_name='Test User',
        )

    def _complete_dosha_test(self):
        return DoshaTest.objects.create(
            user=self.user,
            vata_score=3,
            pitta_score=1,
            kapha_score=1,
            result='Vata',
        )

    def test_home_accessible_without_login(self):
        """Test that home page is accessible without login"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_login_required_for_remedies(self):
        """Test that remedies page requires login"""
        response = self.client.get(reverse('remedies'))
        self.assertRedirects(response, '/login/?next=/remedies/')

    def test_remedies_redirects_to_dosha_test_if_incomplete(self):
        """Test that logged-in users without a DoshaTest are redirected to dosha_test"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('remedies'))
        self.assertRedirects(response, reverse('dosha_test'))

    def test_about_accessible_without_login(self):
        """Test that about page is accessible without login"""
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)

    def test_contact_accessible_without_login(self):
        """Test that contact page is accessible without login"""
        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 200)

    def test_contact_post_saves_to_db(self):
        """Test that contact form submissions are stored in the Contact model"""
        response = self.client.post(reverse('contact'), {
            'name': 'Jane Doe',
            'email': 'jane@example.com',
            'message': 'Hello Ayurveda!',
        }, follow=True)
        self.assertEqual(response.status_code, 200)
        contact = Contact.objects.get(email='jane@example.com')
        self.assertIn('Jane Doe', str(contact))

    def test_authenticated_user_can_access_pages(self):
        """Test that authenticated users with a completed DoshaTest can access all pages"""
        self._complete_dosha_test()
        self.client.login(username='testuser', password='testpass123')

        for name in ('home', 'remedies', 'about', 'contact', 'dosha_test', 'edit_dosha_test', 'feedback'):
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 200, f"Expected 200 for {name}")

    def test_login_page_accessible_without_auth(self):
        """Test that login page is accessible without authentication"""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_register_page_accessible_without_auth(self):
        """Test that register page is accessible without authentication"""
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)

    def test_navigation_shows_correct_links_for_unauthenticated_user(self):
        """Test that navigation shows public pages, login, and register for unauthenticated users"""
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'href="/home/">Home')
        self.assertContains(response, 'href="/about/">About')
        self.assertContains(response, 'href="/contact/">Contact')
        self.assertContains(response, 'href="/login/">Login')
        self.assertContains(response, 'href="/register/">Register')
        self.assertNotContains(response, 'href="/remedies/">Remedies')
        self.assertNotContains(response, 'action="/logout/"')

    def test_navigation_shows_correct_links_for_authenticated_user(self):
        """Test that navigation shows authenticated links and POST logout form"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'href="/home/">Home')
        self.assertContains(response, 'href="/about/">About')
        self.assertContains(response, 'href="/contact/">Contact')
        self.assertContains(response, 'href="/remedies/">Remedies')
        self.assertContains(response, 'href="/dosha-test/">Dosha Test')
        self.assertContains(response, 'href="/feedback/">Feedback')
        self.assertContains(response, 'action="/logout/"')
        self.assertNotContains(response, 'href="/login/">Login')
        self.assertNotContains(response, 'href="/register/">Register')

    def test_search_functionality(self):
        """Test that search functionality works correctly with Disease and Remedy models"""
        self._complete_dosha_test()
        disease = Disease.objects.create(
            name='Test Fever',
            description='Test fever description',
            symptoms='High temperature, chills',
        )
        Remedy.objects.create(
            disease=disease,
            remedy_name='Test Tulsi Tea',
            ingredients='Tulsi leaves, water',
            instructions='Boil and drink warm',
        )

        self.client.login(username='testuser', password='testpass123')

        # Test search with results
        response = self.client.get(reverse('remedies'), {'search': 'fever'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Fever')
        self.assertContains(response, 'Test Tulsi Tea')

        # Test search with no results
        response = self.client.get(reverse('remedies'), {'search': 'nonexistent'})
        self.assertEqual(response.status_code, 200)

    def test_remedies_page_without_search(self):
        """Test that remedies page loads cleanly without a search query"""
        self._complete_dosha_test()
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('remedies'))
        self.assertEqual(response.status_code, 200)

    def test_remedy_str_handles_none_name(self):
        """Test that Remedy.__str__ never crashes when remedy_name is None"""
        remedy = Remedy.objects.create(remedy_name=None)
        self.assertIsInstance(str(remedy), str)
        self.assertIn('Unnamed Remedy', str(remedy))

    def test_ai_engine_uses_disease_model(self):
        """Test that the AI remedy engine imports and queries Disease cleanly"""
        from app.ai_remedy_engine import ai_engine
        Disease.objects.create(
            name='Fever',
            description='Elevated body temperature',
            symptoms='Heat, chills',
        )
        results, confidence, method = ai_engine.get_ai_suggestions('fever')
        self.assertTrue(len(results) >= 1)
        self.assertEqual(confidence, 'high')
        self.assertEqual(method, 'exact')
