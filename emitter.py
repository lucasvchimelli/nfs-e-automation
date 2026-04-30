import dotenv
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from variables import *

dotenv.load_dotenv()


CNPJ = os.getenv('CNPJ')
PASSWORD = os.getenv('PASSWORD')

driver = webdriver.Edge()
driver.get("https://www.nfse.gov.br/EmissorNacional/Login")

wait = WebDriverWait(driver, 20)

# Página inicial de login do emissor nacional de notas fiscais de serviço eletrônicas (NFSe)
cnpj_input = driver.find_element(By.ID, 'Inscricao')
cnpj_input.send_keys(CNPJ)

password_input = driver.find_element(By.ID, 'Senha')
password_input.send_keys(PASSWORD)

botao_login = driver.find_element(By.CLASS_NAME, 'btn-primary')
botao_login.click()
time.sleep(2)

# Parte da nota fiscal

driver.get("https://www.nfse.gov.br/EmissorNacional/DPS/Pessoas")


# Data de competência
form_control_data = driver.find_element(By.ID, 'DataCompetencia')
form_control_data.send_keys(COMPETENCE_DATE)

# Clicar fora do campo para fechar o calendário
body = driver.find_element(By.TAG_NAME, "body")
ActionChains(driver).move_to_element(body).click().perform()
time.sleep(10)


# Tomador de serviço
service_provided = driver.find_element(By.XPATH, "//input[@name='Tomador.LocalDomicilio' and @value='1']")
driver.execute_script("arguments[0].click();", service_provided)

time.sleep(2)

cnpj_of_taker = driver.find_element(By.ID, 'Tomador_Inscricao')
cnpj_of_taker.send_keys(TAKER_CNPJ)

button_search_cnpj = driver.find_element(By.ID, 'btn_Tomador_Inscricao_pesquisar')
button_search_cnpj.click()

if TAKER_PHONE is not None:
    number_of_taker = driver.find_element(By.ID, 'Tomador_Telefone')
    number_of_taker.send_keys(TAKER_PHONE)

if TAKER_EMAIL is not None:
    number_of_taker = driver.find_element(By.ID, 'Tomador_Email')
    number_of_taker.send_keys(TAKER_EMAIL)

# Botão avançar

btn = wait.until(EC.presence_of_element_located((By.ID, "btnAvancar")))

driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)

wait.until(EC.element_to_be_clickable((By.ID, "btnAvancar")))

driver.execute_script("arguments[0].click();", btn)
time.sleep(5)


# Prestação de serviço

# MUNICIPIO

# 1. Espera o SPAN do Select2 estar presente e clica nele
# Usando o seletor da classe que o Select2 cria dinamicamente
span_municipio = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "span[aria-labelledby='select2-LocalPrestacao_CodigoMunicipioPrestacao-container']")))
span_municipio.click()

# Pequena pausa para o campo de busca renderizar (o Select2 tem um delay de animação)
time.sleep(1)

# 2. Localiza o input de busca. No Select2, ele quase sempre tem a classe 'select2-search__field'
# IMPORTANTE: Ele só aparece no DOM depois que você clica no span acima
input_busca = driver.find_element(By.CLASS_NAME, "select2-search__field")

# 3. Digita devagar e espera o resultado aparecer
input_busca.send_keys(SERVICE_CITY)
time.sleep(2) # Tempo para o AJAX da prefeitura buscar a lista

# 4. Envia o ENTER para selecionar o primeiro resultado da lista
input_busca.send_keys(Keys.ENTER)


# CÓDIGO DE TRIBUTAÇÃO NACIONAL
span_tributation = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "span[aria-labelledby='select2-ServicoPrestado_CodigoTributacaoNacional-container']")))
span_tributation.click()

time.sleep(1)

input_busca = driver.find_element(By.CLASS_NAME, "select2-search__field")

input_busca.send_keys(NATIONAL_TAX_CODE)
time.sleep(2) 

input_busca.send_keys(Keys.ENTER)

# O serviço prestado é um caso de...
service_provided = driver.find_element(By.XPATH, "//input[@name='ServicoPrestado.HaExportacaoImunidadeNaoIncidencia' and @value='0']")
driver.execute_script("arguments[0].click();", service_provided)

# Descrição do serviço
service_description = driver.find_element(By.ID, 'ServicoPrestado_Descricao')
service_description.send_keys(SERVICE_DESCRIPTION)

time.sleep(5)

# NBS

nbs_container = wait.until(
    EC.element_to_be_clickable((By.ID, "ServicoPrestado_CodigoNBS_chosen"))
)
nbs_container.click()

# Em vez de buscar pela classe "active", buscamos pelo input que está dentro do ID fixo
# Isso evita o erro de "Element Not Found" se a classe demorar a aparecer
input_nbs = wait.until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "#ServicoPrestado_CodigoNBS_chosen input"))
)

input_nbs.send_keys(NBS_CODE)
time.sleep(1.5) # Tempo para o componente processar o texto
input_nbs.send_keys(Keys.ENTER)

# Informações para obra

address_information = driver.find_element(By.XPATH, "//input[@name='Obra.TipoInformacao' and @value='3']")
driver.execute_script("arguments[0].click();", address_information)

time.sleep(3)

# CEP
form_control_data = wait.until(EC.presence_of_element_located((By.ID, 'Obra_CEP')))
form_control_data.send_keys(CONSTRUCTION_ZIP_CODE)

button_search_cep = wait.until(EC.element_to_be_clickable((By.ID, 'btn_Obra_CEP')))
button_search_cep.click()

# Numero
address_number = wait.until(EC.element_to_be_clickable((By.ID, 'Obra_Numero')))
address_number.send_keys(CONSTRUCTION_NUMBER)

# Complemento
address_complement = wait.until(EC.element_to_be_clickable((By.ID, 'Obra_Complemento')))
address_complement.send_keys(CONSTRUCTION_COMPLEMENT)

# Botão avançar
second_btn = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Avançar')]"))
)

second_btn.click()

# Valores da nota

service_price = driver.find_element(By.ID, 'Valores_ValorServico')
service_price.send_keys(TOTAL_VALUE)

# Botão avançar
last_btn = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Avançar')]"))
)

last_btn.click()


time.sleep(10000)

driver.quit()   