from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):
    def test_homepage_shows_services_and_contact_numbers(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Precision branding')
        self.assertContains(response, 'Vehicle graphics')
        self.assertContains(response, 'Discover more')
        self.assertContains(response, '©')
        self.assertContains(response, 'Inkwell')
        self.assertContains(response, '018 527 5704')
        self.assertContains(response, '079 123 1340')

    def test_homepage_links_to_work(self):
        response = self.client.get(reverse('home'))

        self.assertContains(response, reverse('work'))


class PortfolioPageTests(TestCase):
    def test_work_page_shows_shared_projects(self):
        response = self.client.get(reverse('work'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Rise &amp; Conquer')
        self.assertContains(response, 'Britam')
        self.assertContains(response, 'studio/images/event-poster.jpeg')
        self.assertContains(response, 'studio/images/salon-signage.jpeg')

    def test_testimonials_page_does_not_invent_customer_quotes(self):
        response = self.client.get(reverse('testimonials'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Reviews coming soon.')
        self.assertNotContains(response, '★★★★★')
