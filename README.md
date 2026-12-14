# VoltTrack

API REST para monitoramento de equipamentos industriais, desenvolvida com Django e Django REST Framework. Os dados de temperatura e corrente elétrica são **simulados**, e o sistema detecta medições fora dos limites e gera alertas automaticamente.

<Criei o VoltTrack para unir o que aprendo em Engenharia de Software e em Eletrotécnica, praticando back-end com um problema do mundo industrial: monitorar equipamentos e gerar alertas quando as medições passam dos limites.>

## Funcionalidades

- CRUD de equipamentos industriais
- Registro de medições de temperatura e corrente
- Simulador de medições por linha de comando
- Alertas automáticos quando uma medição passa dos limites do equipamento
- Histórico de manutenções por equipamento
- Indicadores gerais do sistema
- Validação de dados e testes automatizados

## Tecnologias

Python, Django, Django REST Framework, SQLite, python-dotenv, Git e GitHub.

## Como rodar

```
git clone https://github.com/fellypedylon/volttrack-industrial.git
cd volttrack-industrial
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

Copie o arquivo `.env.example` para `.env` e preencha a `SECRET_KEY`. Para gerar uma:

```
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

Depois:

```
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Simulador de medições

```
python manage.py simular_medicoes --quantidade 10
```

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET, POST | `/api/equipamentos/` | Lista e cadastra equipamentos |
| GET, PUT, DELETE | `/api/equipamentos/<id>/` | Consulta, edita e remove um equipamento |
| GET, POST | `/api/medicoes/` | Lista e registra medições (filtro: `?equipamento=<id>`) |
| GET | `/api/alertas/` | Lista alertas (somente leitura) |
| GET, POST | `/api/manutencoes/` | Lista e registra manutenções |
| GET | `/api/indicadores/` | Totais e temperatura média |

### Exemplo de resposta: `/api/indicadores/`

```json
{
  "total_equipamentos": 1,
  "total_medicoes": 10,
  "total_alertas": 7,
  "temperatura_media": 70.42
}
```

## Testes

```
python manage.py test
```

## Próximos passos

- Migrar para PostgreSQL
- Criar uma interface web

## Autor

Fellype Dylon, estudante de Engenharia de Software
GitHub: github.com/fellypedylon