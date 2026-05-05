from django.db import models

class Alert(models.Model):
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message


def analyze_pipeline(data):
    messages = []

    if data.pressure < 40:
        messages.append("🚨 Critical pressure drop detected. Possible pipeline leak.")
    elif data.pressure < 60:
        messages.append("⚠️ Pressure is below normal. Monitor closely.")
    else:
        messages.append("✅ Pressure is within safe operating range.")

    if data.flow_rate < 15:
        messages.append("⚠️ Low flow rate detected. Possible blockage or leak.")
    else:
        messages.append("✅ Flow rate is normal.")

    if data.temperature > 70:
        messages.append("⚠️ High temperature detected. Risk of pipeline damage.")
    else:
        messages.append("✅ Temperature is stable.")

    return messages


class PipelineData(models.Model):
    pressure = models.FloatField()
    flow_rate = models.FloatField()
    temperature = models.FloatField()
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