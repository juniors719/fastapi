import configparser

# Cria um objeto ConfigParser
config = configparser.ConfigParser()

# Adiciona as propriedades
config['DEFAULT'] = {
    'arquivo': 'estoque.xml',
}

# Grava o arquivo config.ini
with open('config.ini', 'w') as configfile:
    config.write(configfile)
