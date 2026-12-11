"""preview_ticket — muestra en consola el comprobante de un grupo de movimiento.

Uso:
    python manage.py preview_ticket <grupo_id>
    python manage.py preview_ticket <grupo_id> --copias 2
"""
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Muestra en consola el comprobante de retiro/devolución sin imprimir."

    def add_arguments(self, parser):
        parser.add_argument("grupo_id", type=int, help="ID del grupo de movimiento")
        parser.add_argument(
            "--copias", type=int, default=1,
            help="Número de copias a mostrar (default: 1)",
        )

    def handle(self, *args, **options):
        from app_inventario.services.printing import ticket_as_text
        from app_inventario.models import GrupoMovimiento

        grupo_id = options["grupo_id"]
        copias   = options["copias"]

        try:
            g = GrupoMovimiento.objects.select_related("destino").get(grupo_id=grupo_id)
        except GrupoMovimiento.DoesNotExist:
            raise CommandError(f"No existe ningún grupo con ID {grupo_id}")

        tipo_label = {"salida": "RETIRO", "devolucion": "RE-INGRESO", "ingreso": "INGRESO"}.get(g.tipo, g.tipo.upper())
        self.stdout.write(self.style.SUCCESS(f"\n── PREVIEW grupo #{grupo_id} · {tipo_label} ──────────────────────────"))

        texto = ticket_as_text(grupo_id, copias)

        # Encuadrar en un ancho fijo para simular el rollo de 42 caracteres
        ANCHO = 44
        borde = "+" + "-" * ANCHO + "+"
        self.stdout.write(borde)
        for linea in texto.splitlines():
            # Dividir líneas largas para no romper el encuadre
            while len(linea) > ANCHO:
                self.stdout.write(f"| {linea[:ANCHO-1]:<{ANCHO-1}} |")
                linea = "  " + linea[ANCHO-1:]
            self.stdout.write(f"| {linea:<{ANCHO}} |")
        self.stdout.write(borde)
        self.stdout.write("")
