# ⚡ NFS-e Automation Pro: RPA para Emissor Nacional

![GitHub License](https://img.shields.io/badge/license-MIT-green)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![Selenium](https://img.shields.io/badge/Selenium-Automation-43B02A?logo=selenium)
![RPA](https://img.shields.io/badge/Solution-RPA-orange)

Este projeto é uma solução de **RPA (Robotic Process Automation)** desenvolvida em Python para automatizar o fluxo crítico de preenchimento de Notas Fiscais de Serviço eletrônicas (NFS-e) no Portal Nacional.

O script utiliza técnicas de **Web Scraping** e **Browser Automation** para navegar por interfaces complexas, lidar com componentes assíncronos e garantir a integridade dos dados fiscais injetados.

## 🚀 Diferenciais Técnicos

- **Arquitetura de Segurança:** Implementação de `.env` para proteção de credenciais sensíveis (CNPJ/Senha), impedindo o vazamento de dados em repositórios públicos.
- **Dynamic Element Handling:** Otimizado para lidar com componentes de UI complexos como `Select2` e `Chosen`, utilizando **Explicit Waits** (`WebDriverWait`) para garantir estabilidade operacional.
- **Data Injection:** Automação completa do fluxo de dados: Tomador, Serviço, código de tributação nacional, NBS e informações de obra.
- **Human-in-the-loop:** O robô executa 99% do trabalho repetitivo e entra em estado de *hold* na tela final, permitindo que o usuário revise os dados antes da emissão definitiva.

## ⚙️ Instalação e Setup Rápido

Siga os comandos abaixo no seu terminal para preparar o ambiente:

### 1. Clonar e Instalar Dependências

```bash
# Clonar o repositório
git clone [https://github.com/lucasvchimelli/nfs-e-automation.git](https://github.com/lucasvchimelli/nfs-e-automation.git)
cd nfs-e-automation

# Criar e ativar ambiente virtual (isolamento de dependências)
python -m venv venv

# Instalar bibliotecas necessárias
pip install -r requirements.txt
```

#### 2. Configurar Camada de Segurança e Dados

O projeto utiliza arquivos de exemplo para garantir que seus dados reais nunca sejam expostos ao controle de versão.

```
# Gerar arquivo de segredos a partir do modelo
cp .env.example .env

# Gerar arquivo de dados da nota a partir do modelo
cp variables_example.py variables.py
```

**Nota:** Edite os arquivos `.env` (Login) e `variables.py` (Dados da Nota) com suas informações reais antes de prosseguir.

##### 3. Execução do RPA

```
# Iniciar o motor de automação
python emitter.py
```

## 🛠️ Tecnologias e Conceitos Aplicados

* **Python 3:** Linguagem base.
* **Selenium WebDriver:** Orquestração da navegação e manipulação do DOM.
* **Web Scraping/Automation:** Identificação dinâmica de elementos via XPATH e Seletores CSS.
* **Dotenv:** Gestão de variáveis de ambiente.
* **ActionChains:** Automação de interações complexas de interface.

## 📊 Fluxo de Operação

1. **Auth Layer:** Bypass automatizado na tela de login com credenciais locais protegidas.
2. **RPA Mapping:** Mapeamento e preenchimento de campos de tributação, códigos NBS e endereços de obra.
3. **Hold for Review:** O script encerra sua execução com um `time.sleep` estendido na tela de resumo. **A emissão final deve ser feita manualmente pelo usuário após a conferência.**
