from fastapi import Header, HTTPException
from usuarios.repositorio import buscar_por_token


def usuario_atual(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Token não informado."
        )

    token = authorization.replace("Bearer ", "")

    usuario = buscar_por_token(token)

    if not usuario:
        raise HTTPException(
            status_code=401,
            detail="Token inválido."
        )

    return usuario