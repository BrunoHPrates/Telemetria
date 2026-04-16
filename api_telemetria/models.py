from django.db import models

# Create your models here.
class Marca(models.Model):
    nome = models.CharField(max_length=20)

    def __str__(self):
        return self.nome

class Modelo(models.Model):
    nome = models.CharField(max_length=20)

    def __str__(self):
        return self.nome
    
class Veiculo(models.Model):
    descricao = models.CharField(max_length=50)
    marca = models.ForeignKey(Marca, on_delete=models.DO_NOTHING)
    modelo = models.ForeignKey(Modelo, on_delete=models.DO_NOTHING)
    ano = models.IntegerField()
    horimetro = models.IntegerField()

    def __str__(self):
        return self.descricao
    
class UnidadeMedida(models.Model):
    nome = models.CharField(max_length=20)

    def __str__(self):
        return self.nome
    
class Medicao(models.Model):
    tipo = models.CharField(max_length=20)
    unidadeMedida = models.ForeignKey(UnidadeMedida, on_delete=models.DO_NOTHING)

    def __str__(self):
        return self.tipo

class MedicaoVeiculo(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.DO_NOTHING)
    medicao = models.ForeignKey(Medicao, on_delete=models.DO_NOTHING)
    data = models.DateTimeField()
    valor = models.DecimalField(decimal_places=2, max_digits=6)

class MedicaoVeiculoTemp(models.Model):
    veiculoid = models.ForeignKey('Veiculo', on_delete=models.DO_NOTHING)
    medicaoid = models.ForeignKey('Medicao', on_delete=models.DO_NOTHING)
    data = models.DateTimeField()
    valor = models.DecimalField(max_digits=6, decimal_places=2)
    arquivoid = models.CharField(max_length=256, db_index=True)