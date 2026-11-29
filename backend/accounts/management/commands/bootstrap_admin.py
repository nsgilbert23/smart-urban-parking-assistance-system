
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Create the initial production administrator."

    def handle(self, *args, **options):
        User = get_user_model()

        email = os.environ.get("BOOTSTRAP_ADMIN_EMAIL")
        password = os.environ.get("BOOTSTRAP_ADMIN_PASSWORD")

        if not email or not password:
            raise CommandError("Bootstrap administrator credentials are missing.")

        email = User.objects.normalize_email(email)

        if User.objects.filter(email__iexact=email).exists():
            raise CommandError(
                "An account with this email already exists. No account was changed."
            )

        User.objects.create_superuser(
            email=email,
            password=password,
            first_name="System",
            last_name="Administrator",
        )

        self.stdout.write(
            self.style.SUCCESS("Initial administrator created successfully.")
        )
