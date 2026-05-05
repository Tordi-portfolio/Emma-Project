from django.db import models

class Alert(models.Model):
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message


def analyze_pipeline(data):
    messages = []

    # PRESSURE
    if data.pressure < 40:
        messages.append("🚨 Critical pressure drop detected. Possible pipeline leak.")
    elif data.pressure < 60:
        messages.append("⚠️ Pressure is below normal. Monitor closely.")
    else:
        messages.append("✅ Pressure is within safe operating range.")

    # FLOWRATE
    if data.flow_rate < 15:
        messages.append("⚠️ Low flow rate detected. Possible blockage or leak.")
    else:
        messages.append("✅ Flow rate is normal.")

    # EMPERATURE
    if data.temperature > 70:
        messages.append("⚠️ High temperature detected. Risk of pipeline damage.")
    else:
        messages.append("✅ Temperature is stable.")
    
    # DENSITY (NEW)
    if data.density < 600:
        messages.append("⚠️ Low fluid density (possible gas-rich mixture)")
    elif data.density > 900:
        messages.append("⚠️ High density fluid detected (heavy crude)")
    else:
        messages.append("✅ Density within normal range")

    # VISCOSITY (NEW)
    if data.viscosity > 5:
        messages.append("⚠️ High viscosity (flow resistance increased)")
    else:
        messages.append("✅ Viscosity normal")

    return messages


class PipelineData(models.Model):
    pressure = models.FloatField()
    flow_rate = models.FloatField()
    temperature = models.FloatField()

    density = models.FloatField(default=0)      # kg/m³
    viscosity = models.FloatField(default=0)    # Pa.s or cP
    
    interpretation = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        results = analyze_pipeline(self)
        self.interpretation = " | ".join(results)

        # Create alerts
        if "🚨" in self.interpretation or "⚠️" in self.interpretation:
            Alert.objects.create(message=self.interpretation)

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.pressure} | {self.flow_rate}"