
# Django Linktree

Um clone simples do serviço Linktree construído com Python e Django. Este projeto foi desenvolvido como uma forma de aprender e demonstrar os conceitos fundamentais do framework Django.

# Descrição do Projeto

O objetivo é criar uma aplicação web onde usuários podem se cadastrar e criar uma página de perfil pública para listar todos os seus links importantes (redes sociais, portfólios, etc.), de forma centralizada.

## Funcionalidades Atuais (v0.1)

* **Painel de Administração:** Gerenciamento de usuários e links através do painel de admin nativo do Django.
* **Perfis Públicos:** Páginas de perfil dinâmicas (ex: `/p/seu-usuario/`) que exibem a lista de links de um usuário específico.
* **Estrutura MVT:** Projeto estruturado com a arquitetura Model-View-Template do Django.

## Tecnologias Utilizadas

* **Back-end:** Python, Django
* **Banco de Dados:** SQLite3 (padrão do Django para desenvolvimento)
* **Front-end:** HTML Básico (via Django Templates)

---

## Como Rodar o Projeto Localmente

Siga os passos abaixo para executar o projeto na sua máquina.

### Pré-requisitos

* [Python 3.10+](https://www.python.org/downloads/)
* [Git](https://git-scm.com/downloads)

### Instalação

**1. Clone o repositório:**
```bash
git clone https://github.com/gustavocortelassi/django-linktree.git
cd django-linktree
```

**2. Crie e ative um ambiente virtual (venv):**

```bash
# Criar o venv
python -m venv venv

# Ativar no Windows (PowerShell)
.\venv\Scripts\activate

# Ativar no macOS/Linux
source venv/bin/activate
```

**3. Instale as dependências:**
```bash
pip install -r requirements.txt
```
**4. Execute as migrações do banco de dados:** Este comando cria o arquivo de banco de dados (db.sqlite3) com todas as tabelas necessárias.

```bash
python manage.py migrate
```

**5. Crie um superusuário (administrador):** Você precisará de um usuário para acessar o painel /admin e criar seus links.

```bash
python manage.py createsuperuser
(Preencha seu nome de usuário, e-mail e senha)
```

**6. Inicie o servidor de desenvolvimento:**

```bash
python manage.py runserver
```

## Utilização
Pronto! O projeto está rodando.

Acesse o Painel Admin: Abra http://127.0.0.1:8000/admin/ e faça login com o superusuário que você criou.

Crie seu primeiro link: Na página de admin, vá até a seção "LINKS" > "Links" e clique em "+ Adicionar". Associe o link ao seu usuário, dê um título (ex: "Meu GitHub") e coloque a URL.

Veja sua página pública: Acesse http://127.0.0.1:8000/p/SEU-USUARIO/ (troque SEU-USUARIO pelo nome de usuário que você criou). Você verá seu link na página!
