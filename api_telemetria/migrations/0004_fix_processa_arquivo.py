from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ('api_telemetria', '0003_rename_medicao_medicaoveiculotemp_medicaoid_and_more'),
    ]

    operations = [
        migrations.RunSQL(
            sql="""
                DROP PROCEDURE IF EXISTS processa_arquivo;
                CREATE PROCEDURE processa_arquivo(IN p_arquivoid VARCHAR(100))
                BEGIN
                    INSERT INTO api_telemetria_medicaoveiculo
                        (`data`, `valor`, `medicao_id`, `veiculo_id`)
                    SELECT
                        `data`,
                        `valor`,
                        `medicaoid_id`,
                        `veiculoid_id`
                    FROM api_telemetria_medicaoveiculotemp
                    WHERE arquivoid = p_arquivoid;

                    DELETE FROM api_telemetria_medicaoveiculotemp
                    WHERE arquivoid = p_arquivoid;
                END;
            """,
            reverse_sql="DROP PROCEDURE IF EXISTS processa_arquivo;",
        ),
    ]
