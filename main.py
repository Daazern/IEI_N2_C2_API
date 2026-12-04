import requests
from auxiliares import url_posts

respuesta = requests.get(url_posts)
if respuesta:
    print(f'\n{respuesta.status_code}')
    print(f'\n{respuesta.headers}')
    print(f'\n{respuesta.content}')
    print(f'\n{respuesta.json()}')