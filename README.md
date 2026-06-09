# Projeto ESS - Deteccao de Quedas com Camera

Aplicacao em Python que usa a webcam, OpenCV e MediaPipe para analisar a postura de uma pessoa em tempo real e sinalizar uma possivel queda.

O programa abre a camera, deteta pontos principais do corpo, calcula a inclinacao do tronco e verifica se a pessoa fica imovel depois de uma posicao suspeita. Quando as condicoes sao cumpridas, aparece um aviso no ecra.

## Funcionalidades

- Captura de video em tempo real atraves da webcam.
- Deteccao de pose com MediaPipe.
- Calculo do angulo do tronco.
- Identificacao de movimento brusco ou corpo na horizontal.
- Confirmacao de possivel queda quando a pessoa fica imovel.
- Mensagens visuais no video: estado normal, possivel queda e queda detetada.

## Requisitos

- Python 3.10
- Webcam funcional
- Permissao de acesso a camera no sistema operativo
- macOS ou Linux

As dependencias Python estao em `requirements.txt`:

```txt
mediapipe
opencv-contrib-python
numpy
```

## Instalar

Cria o ambiente virtual e instala as dependencias com:

```bash
./setup_venv.sh
```

No macOS, se ainda nao tiveres Python 3.10, instala primeiro com:

```bash
brew install python@3.10
```

Em Linux, instala Python 3.10 e o modulo de ambientes virtuais pelo gestor de pacotes da tua distribuicao.

## Como usar

Ativa o ambiente virtual:

```bash
source venv310/bin/activate
```

Depois executa a aplicacao:

```bash
python teste.py
```

Tambem podes usar o script de execucao:

```bash
./run.sh
```

Para fechar a janela da camera, carrega em `Esc`.

## Ficheiros principais

- `teste.py`: codigo principal da aplicacao.
- `requirements.txt`: dependencias Python necessarias.
- `setup_venv.sh`: cria o ambiente virtual `venv310` e instala as dependencias.
- `run.sh`: executa a aplicacao usando o Python do `venv310`.
- `pose_landmarker_full.task`: modelo MediaPipe usado para detecao de pose.
- `pose_landmarker_lite.task`: versao mais leve do modelo de pose.

## Notas para publicar no GitHub

Os ambientes virtuais nao devem ser publicados no GitHub. Pastas como `venv/`, `venv310/` e `venv310_antigo/` guardam ficheiros especificos da maquina onde foram criadas e podem ocupar centenas de MB.

O correto e publicar o codigo, os scripts, o `requirements.txt` e os modelos necessarios. Quem clonar o projeto deve criar o seu proprio ambiente virtual com:

```bash
./setup_venv.sh
```

## Problemas comuns

Se aparecer um erro relacionado com a camera, confirma que o Terminal ou o VS Code tem permissao para usar a webcam.

No macOS:

```txt
Definicoes do Sistema > Privacidade e Seguranca > Camara
```

Se o modelo nao for encontrado, confirma que `pose_landmarker_full.task` esta na mesma pasta que `teste.py`.
