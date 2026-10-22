# VoltTrack Industrial

Projeto em desenvolvimento.

## Configuração local

1. Crie e ative um ambiente virtual Python.
2. Instale as dependências:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Crie seu arquivo local de ambiente a partir do modelo:

   ```powershell
   Copy-Item .env.example .env
   ```

4. Preencha os valores necessários em `.env`. Gere uma `SECRET_KEY` exclusiva
   para cada ambiente e não compartilhe nem envie esse arquivo ao GitHub.

O `.env.example` contém apenas nomes e valores de exemplo; o código da
aplicação deve ser configurado para ler essas variáveis conforme forem usadas.

## Segurança no Git

- `.env`, bancos de dados locais, caches e arquivos de ambiente virtual são
  ignorados pelo Git.
- `.env.example` pode ser versionado porque não deve conter credenciais reais.
- Antes de enviar alterações, confira `git status` e nunca force o envio de
  segredos para o repositório.