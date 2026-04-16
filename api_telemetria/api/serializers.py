from rest_framework import serializers
from api_telemetria import models

class MarcaSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Marca
        fields = "__all__"
        extra_kwargs = {
            'id': {'help_text': 'Identificador da marca do veículo'},
            'nome': {'help_text': 'Nome da marca do veículo'}
        }

class ModeloSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Modelo
        fields = "__all__"
        extra_kwargs = {
            'id': {'help_text': 'Identificador do modelo do veículo'},
            'nome': {'help_text': 'Nome do modelo do veículo'}
        }

class VeiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Veiculo
        fields = "__all__"
        extra_kwargs = {
            'id': {'help_text': 'Identificador do veículo'},
            'descricao': {'help_text': 'Descrição do veículo, exemplo: Trator John Deere 2020'},
            'marca': {'help_text': 'Identificador da marca do veículo. Buscar no Get da Api marca'},
            'modelo': {'help_text': 'Identificador do modelo do veículo. Buscar no Get da Api modelo'},
            'ano': {'help_text': 'Ano de fabricação do veículo'},
            'horimetro': {'help_text': 'Valor atual do horímetro do veículo, essa informação deve vir da automação'}
        }

class UnidadeMedidaSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.UnidadeMedida
        fields = "__all__"
        extra_kwargs = {
            'id': {'help_text': 'Identificador da unidade de medida'},
            'nome': {'help_text': 'Nome da unidade de medida, exemplo: Horímetro, Velocidade, Temperatura, etc'}
        }

class MedicaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Medicao
        fields = "__all__"
        extra_kwargs = {
            'id': {'help_text': 'Identificador do tipo de medição'},
            'tipo': {'help_text': 'Tipo da medição'},
            'unidadeMedida': {'help_text': 'Identificador da unidade de medida. Buscar no Get da Api unidadeMedida'}
        }

class MedicaoVeiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.MedicaoVeiculo
        fields = "__all__"
        extra_kwargs = {
            'id': {'help_text': 'Identificador da medição do veículo'},
            'veiculo': {'help_text': 'identificador do veículo. Buscar no Get da Api veículo'},
            'medicao': {'help_text': 'identificador do tipo de medição. Buscar no Get da Api medição'},
            'data': {'help_text': 'Data e hora da medição realizada, essa informação deve vir da automação'},
            'valor': {'help_text': 'Valor medido na automação'}
        }

class UploadCSVSerializer(serializers.Serializer):
    arquivo = serializers.FileField()

    def validate_arquivo(self, value):
        if not value.name.lower().endswith('.csv'):
            raise serializers.ValidationError("O arquivo deve ser um arquivo CSV.")
        return value
    

class MedicaoVeiculoTempSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.MedicaoVeiculoTemp
        fields = "__all__"