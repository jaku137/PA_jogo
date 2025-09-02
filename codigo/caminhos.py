import os

RAIZ_PROJETO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


PASTA_ASSET = os.path.join(RAIZ_PROJETO, 'asset')

def caminho_asset(nome_arquivo):
    return os.path.join(PASTA_ASSET, nome_arquivo)
