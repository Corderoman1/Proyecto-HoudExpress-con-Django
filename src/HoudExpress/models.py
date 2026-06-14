from django.db import models

CHOICES_ESTADO = [
    ("PE", "Pendiente"),
    ("ET", "En transito"),
    ("EN", "Entregado"),
]

# Create your models here.

class guias(models.Model):
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    destinatario = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado_inicial = models.CharField(max_length=2, choices=CHOICES_ESTADO, default="PE")

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        guia_historial.objects.create(guia=self, estado=self.estado_inicial)

    def __str__(self):
        return f"Guía {self.id}: {self.origen} -> {self.destino} ({self.get_estado_inicial_display()})"

class guia_historial(models.Model):
    guia = models.ForeignKey(guias, on_delete=models.CASCADE, related_name="historial")
    estado = models.CharField(max_length=2, choices=CHOICES_ESTADO)
    fecha_cambio = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Historial de Guía {self.guia.id}: {self.get_estado_display()} el {self.fecha_cambio}"