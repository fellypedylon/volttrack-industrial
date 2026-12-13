import random

from django.core.management.base import BaseCommand

from equipamentos.models import Equipamento, Medicao

from equipamentos.alertas import verificar_medicao


class Command(BaseCommand):
    help = "Gera medições simuladas para todos os equipamentos"

    def add_arguments(self, parser):
        parser.add_argument("--quantidade", type=int, default=5)

    def handle(self, *args, **options):
        equipamentos = Equipamento.objects.all()

        if not equipamentos:
            self.stdout.write("Nenhum equipamento cadastrado.")
            return

        total_alertas = 0

        for equipamento in equipamentos:
            for _ in range(options["quantidade"]):
                medicao = Medicao.objects.create(
                    equipamento=equipamento,
                    temperatura=round(random.uniform(40, 95), 2),
                    corrente=round(random.uniform(10, 60), 2),
                )
                total_alertas += len(verificar_medicao(medicao))

        self.stdout.write(self.style.SUCCESS("Medições geradas!"))
        self.stdout.write(f"Alertas gerados: {total_alertas}")