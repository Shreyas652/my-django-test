#!/usr/bin/env python3
"""
Simple Django test script.

This script verifies that Django can be imported, minimal settings
can be configured, and django.setup() runs without errors.

Usage:
    python django_test.py

Run after installing Django (see README.md).
"""

import sys


def main():
    try:
        import django
        print("Imported Django version:", django.get_version())
    except Exception as e:
        print("Failed to import Django:", e)
        print("Install Django with: pip install -r requirements.txt")
        return 2

    from django.conf import settings

    if not settings.configured:
        # Minimal settings for a light-weight django.setup()
        settings.configure(
            DEBUG=True,
            SECRET_KEY="test-secret-key",
            INSTALLED_APPS=[],
            DATABASES={
                "default": {
                    "ENGINE": "django.db.backends.sqlite3",
                    "NAME": ":memory:",
                }
            },
            ALLOWED_HOSTS=["*"],
        )

    try:
        django.setup()
        print("django.setup() completed successfully.")
    except Exception as e:
        print("django.setup() failed:", e)
        return 3

    # Quick smoke check for a commonly used component
    try:
        from django.urls import reverse  # noqa: F401
        print("Basic Django components are available (django.urls.reverse imported).")
    except Exception as e:
        print("Warning: couldn't import some Django components:", e)

    print("Minimal Django test finished — everything looks OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
