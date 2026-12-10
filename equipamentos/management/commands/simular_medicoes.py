import random

from django.core.management.base import BaseCommand

from equipamentos.models import Equipamento, Medicao


class Command(BaseCommand):
    help = "Gera medições simuladas para todos os equipamentos"

    def add_arguments(self, parser):
        parser.add_argument("--quantidade", type=int, default=5)

    def handle(self, *args, **options):
        equipamentos = Equipamento.objects.all()

        if not equipamentos:
            self.stdout.write("Nenhum equipamento cadastrado.")
            return

        for equipamento in equipamentos:
            for _ in range(options["quantidade"]):
                Medicao.objects.create(
                    equipamento=equipamento,
                    temperatura=round(random.uniform(40, 95), 2),
                    corrente=round(random.uniform(10, 60), 2),
                )

        self.stdout.write(self.style.SUCCESS("Medições geradas!"))