
from django.test import TestCase
from django.urls import reverse
from .models import CustomUser


class AuthenticationTests(TestCase):

    def setUp(self):
        self.email = "testuser@example.com"
        self.password = "StrongPass!482"
        
        self.user = CustomUser(
                email=self.email,
                first_name="Test",
                last_name="User"
        )
        
        self.user.set_password(self.password)
        self.user.save()
    

    # ---------------- REGISTRATION TESTS ----------------

    def test_registration_with_valid_data(self):
        response = self.client.post(reverse('register'), {
            'email': 'newuser@example.com',
            'first_name': 'New',
            'last_name': 'User',
            'password1': 'StrongPass!482',
            'password2': 'StrongPass!482'
        })

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('login'))

        self.assertTrue(
            CustomUser.objects.filter(
                email='newuser@example.com'
            ).exists()
        )

    def test_registration_with_invalid_email(self):
        response = self.client.post(reverse('register'), {
            'email': 'invalid-email',
            'first_name': 'New',
            'last_name': 'User',
            'password1': 'StrongPass!482',
            'password2': 'StrongPass!482'
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            CustomUser.objects.filter(email='invalid-email').exists()
        )

    def test_registration_with_duplicate_email(self):
        response = self.client.post(reverse('register'), {
            'email': self.email,
            'first_name': 'Another',
            'last_name': 'User',
            'password1': 'StrongPass!482',
            'password2': 'StrongPass!482'
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            CustomUser.objects.filter(email=self.email).count(), 1
        )

    def test_registration_with_mismatching_passwords(self):
        response = self.client.post(reverse('register'), {
            'email': 'different@example.com',
            'first_name': 'New',
            'last_name': 'User',
            'password1': 'StrongPass!482',
            'password2': 'DifferentPass!123'
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            CustomUser.objects.filter(
                email='different@example.com'
            ).exists()
        )

    # ---------------- LOGIN TESTS ----------------

    def test_login_with_valid_credentials(self):
        response = self.client.post(reverse('login'), {
            'username': self.email,
            'password': self.password
        })

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('dashboard'))
        self.assertIn('_auth_user_id', self.client.session)

    def test_login_with_incorrect_password(self):
        response = self.client.post(reverse('login'), {
            'username': self.email,
            'password': 'WrongPassword!123'
        })

        self.assertEqual(response.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session)

    # ---------------- LOGOUT TESTS ----------------

    def test_logout_with_post_request(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse('logout'))

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('home'))
        self.assertNotIn('_auth_user_id', self.client.session)

    # ---------------- PROFILE UPDATE TESTS ----------------

    def test_profile_update_with_valid_data(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse('profile'), {
            'first_name': 'Updated',
            'last_name': 'Student',
            'email': 'updated@example.com'
        })

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('profile'))

        self.user.refresh_from_db()

        self.assertEqual(self.user.first_name, 'Updated')
        self.assertEqual(self.user.last_name, 'Student')
        self.assertEqual(self.user.email, 'updated@example.com')

    def test_unauthenticated_user_cannot_access_profile(self):
        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)



    # ---------------- PASSWORD CHANGE TESTS ----------------

    def test_password_change_with_valid_data(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse('change_password'), {
            'old_password': self.password,
            'new_password1': 'NewStrongPass!583',
            'new_password2': 'NewStrongPass!583',
        })

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('profile'))

        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password('NewStrongPass!583'))

        # User should remain logged in after password change.
        self.assertIn('_auth_user_id', self.client.session)

    def test_password_change_with_incorrect_old_password(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse('change_password'), {
            'old_password': 'WrongPassword!123',
            'new_password1': 'NewStrongPass!583',
            'new_password2': 'NewStrongPass!583',
        })

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('profile'))

        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password(self.password))

    # ============================================================
    # BOUNDARY VALUE ANALYSIS (BVA) TEST CASES
    # ============================================================

    # BVA-01: Test password below minimum length (7 characters).
    # Expected: Registration should be rejected.
    def test_bva_password_below_minimum_length(self):
        response = self.client.post(reverse('register'), {
            'email': 'bva7@example.com',
            'first_name': 'Boundary',
            'last_name': 'Test',
            'password1': 'Abc!xY7',
            'password2': 'Abc!xY7',
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            CustomUser.objects.filter(email='bva7@example.com').exists()
        )

    # BVA-02: Test password at minimum length (8 characters).
    # Expected: Registration should be accepted.
    def test_bva_password_at_minimum_length(self):
        response = self.client.post(reverse('register'), {
            'email': 'bva8@example.com',
            'first_name': 'Boundary',
            'last_name': 'Test',
            'password1': 'Abc!xY78',
            'password2': 'Abc!xY78',
        })

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            CustomUser.objects.filter(email='bva8@example.com').exists()
        )

    # BVA-03: Test password above minimum length (9 characters).
    # Expected: Registration should be accepted.
    def test_bva_password_above_minimum_length(self):
        response = self.client.post(reverse('register'), {
            'email': 'bva9@example.com',
            'first_name': 'Boundary',
            'last_name': 'Test',
            'password1': 'Abc!xY789',
            'password2': 'Abc!xY789',
        })

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            CustomUser.objects.filter(email='bva9@example.com').exists()
        )

    # BVA-04: Test first name at maximum allowed length (150 characters).
    # Expected: Registration should be accepted.
    def test_bva_first_name_at_maximum_length(self):
        response = self.client.post(reverse('register'), {
            'email': 'bva150@example.com',
            'first_name': 'A' * 150,
            'last_name': 'Test',
            'password1': 'StrongPass!482',
            'password2': 'StrongPass!482',
        })

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            CustomUser.objects.filter(email='bva150@example.com').exists()
        )

    # BVA-05: Test first name above maximum allowed length (151 characters).
    # Expected: Registration should be rejected.
    def test_bva_first_name_above_maximum_length(self):
        response = self.client.post(reverse('register'), {
            'email': 'bva151@example.com',
            'first_name': 'A' * 151,
            'last_name': 'Test',
            'password1': 'StrongPass!482',
            'password2': 'StrongPass!482',
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            CustomUser.objects.filter(email='bva151@example.com').exists()
        )
