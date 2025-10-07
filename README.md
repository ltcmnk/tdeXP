# Sistema IoT (TDE2)

Aplicação Flask com autenticação usando Flask-Login a partir do Exercício 19, protegendo todas as rotas internas (home, cadastro, listagens e remoções). Interface modernizada com layout unificado e componentes reutilizáveis.

## 🎥 Vídeo de Demonstração

```
[Coloque o link do vídeo aqui]
```

> O vídeo (até 5 minutos) deve mostrar: login com 2 usuários diferentes, navegação entre páginas, cadastro e remoção de sensores, atuadores e remoção de usuário (exceto admin e usuário logado), além do logout.

---
## ✅ Funcionalidades Implementadas
| Categoria | Funcionalidade | Protegida por Login |
|-----------|----------------|---------------------|
| Autenticação | Login / Logout | Sim |
| Usuários | Cadastrar Usuário | Sim |
| Usuários | Listar Usuários | Sim |
| Usuários | Remover Usuário (restrições) | Sim |
| Sensores | Cadastrar Sensor | Sim |
| Sensores | Listar Sensores | Sim |
| Sensores | Remover Sensor | Sim |
| Atuadores | Cadastrar Atuador | Sim |
| Atuadores | Listar Atuadores | Sim |
| Atuadores | Remover Atuador | Sim |
| UI | Dashboard com cards e ações rápidas | Sim |
| Segurança | Rotas @login_required | Sim |

Restrições de remoção de usuário:
- Não remove o usuário logado
- Usuário `admin` é protegido

---
## 🗂 Estrutura Principal
```
TDE2/
  app.py
  requirements.txt
  templates/
    base.html
    login.html
    home.html
    users.html | remove_user.html | register_user.html
    sensors.html | register_sensor.html | remove_sensor.html
    actuators.html | register_actuator.html | remove_actuator.html
  static/
    css/styles.css
```

---
## 🚀 Como Executar
```bash
# 1. Criar (se necessário) e ativar ambiente
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Executar
python app.py

# 4. Acessar
http://127.0.0.1:8080
```

### Credenciais de Teste
```
admin / adm123
user2 / user2123
```

---
## 🧩 Tecnologias
- Flask 3.x
- Flask-Login 0.7.x
- HTML + Jinja2
- CSS custom (layout responsivo + dark theme)

---
## 🔐 Autenticação
- Implementação baseada em `UserMixin`
- Gerenciamento em memória (dicionários) — simples para fins didáticos
- `login_manager.login_view = 'login'`
- Uso de `@login_required` em todas as rotas internas

---
## 🧪 Teste Rápido Manual
1. Login como `admin`
2. Cadastrar 1 sensor e 1 atuador
3. Logout
4. Login como `user2`
5. Listar e remover sensor
6. Tentar remover `admin` (mensagem de bloqueio)
7. Logout