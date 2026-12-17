codigo = int(input("Digite o codigo de estado HTTP(EX: 200, 404,500):"))
match codigo:
    case 200:
        print("200 - ok (Requisicao bem-sucedida)")
    case 301:
        print("301 - moved permanentemente(movido permanentemente)")
    case 403:
        print("403 - Forbidden(acesso Proibido)")
    case 404:
        print("404 - Not found(Pagina nao encontrada)")
    case 500:
        print("500 - internal server error(erro interno do servidor)")
    case 503:
        print("503 - service unavailable(Servico Invalido)")

    case c if 100 <= c <= 199:
        print(f"{c} - 1xx informativo")
    case c if 200 <= c <= 299:
        print(f"{c} - 2xx sucesso")
    case c if 300 <= c <= 399:
        print(f"{c} - 3xx Redirecioneamento")
    case c if 400 <= c <= 499:
        print(f"{c} - 4xx Erro do Cliente")
    case c if 500 <= c<= 599:
        print(f"{c} - 5xx Erro do servidor")
    case _:
        print("Codigo TTTP Invalido!")