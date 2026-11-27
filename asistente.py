"""Asistente de demostración con herramienta local y manejo de fallos."""


def consultar_glosario(termino):
    terminos = {"token": "Unidad de texto que procesa un modelo.", "contexto": "Información disponible para responder."}
    clave = termino.strip().lower()
    if not clave:
        raise ValueError("Falta el término")
    if clave not in terminos:
        raise LookupError("Término no disponible")
    return terminos[clave]


def responder(termino, herramienta=consultar_glosario):
    try:
        return {"estado": "ok", "respuesta": herramienta(termino)}
    except (ValueError, LookupError) as error:
        return {"estado": "sin_resultado", "respuesta": str(error)}
    except Exception:
        return {"estado": "error_herramienta", "respuesta": "No pude consultar el glosario. Inténtalo más tarde."}


if __name__ == "__main__":
    print(responder(input("Término: "))["respuesta"])
