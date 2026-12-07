import json

mensaje = {"comunidad": "Cloud Native Moquegua", "estado": "ok"}
print(json.dumps(mensaje, ensure_ascii=False))
