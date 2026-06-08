from django.core.management import call_command
from django.core.management.base import BaseCommand

from stations.models import Station


class Command(BaseCommand):
    help = "Load initial station data only when the database is empty."

    def handle(self, *args, **options):
        if Station.objects.exists():
            self.stdout.write("Station data already exists; skipping initial data import.")
            return

        call_command("loaddata", "fixtures/initial_data.json")
        self.stdout.write(self.style.SUCCESS("Initial station data imported."))
