from django.test import TestCase

from django.urls import reverse

from rest_framework import status
from rest_framework.test import APITestCase

from apps.users.models import User


class TestAuthenticationAPI(
    APITestCase
):

    def test_login(self):

        User.objects.create_user(
            username="testuser",
            email="test@test.com",
            password="password123"
        )

        response = self.client.post(
            reverse(
                "token_obtain_pair"
            ),
            {
                "email":
                    "test@test.com",
                "password":
                    "password123"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn(
            "access",
            response.data
        )

    def test_register_user(self):

        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "testuser",
                "email": "test@test.com",
                "password": "password123"
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            User.objects.count(),
            1
        )


    def test_duplicate_email(self):

        User.objects.create_user(
            username="user1",
            email="test@test.com",
            password="password123"
        )

        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "user2",
                "email": "test@test.com",
                "password": "password123"
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_invalid_login(self):

        response = self.client.post(
            reverse("token_obtain_pair"),
            {
                "email": "wrong@test.com",
                "password": "wrongpass"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_register_missing_email(self):

        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "testuser",
                "password": "password123"
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_refresh_token(self):
        user = User.objects.create_user(
        username="testuser",
        email="test@test.com",
        password="password123"
        )

        login = self.client.post(
            reverse("token_obtain_pair"),
            {
                "email": "test@test.com",
                "password": "password123"
            },
            format="json"
        )

        refresh = login.data["refresh"]

        response = self.client.post(
            reverse("token_refresh"),
            {
                "refresh": refresh
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn(
            "access",
            response.data
        )