def converter_unidades(entrada):
    valor, origem, destino = entrada
    
    if origem == destino:
        return valor

    match (origem, destino):
        case ("W", "kW"):
            return valor / 1000
        case ("kW", "W"):
            return valor * 1000
        case ("W", "HP"):
            return valor / 745.7
        case ("HP", "W"):
            return valor * 745.7
        case ("kW", "HP"):
            return (valor * 1000) / 745.7
        case ("HP", "kW"):
            return (valor * 745.7) / 1000 
        
        case ("Pa", "bar"):
            return valor / 100_000
        case ("bar", "Pa"):
            return valor * 100_000
        case ("Pa", "psi"):
            return valor / 6894.76
        case ("psi", "Pa"):
            return valor * 6894.76
        case ("bar", "psi"):
            return valor * 14.5038
        case ("psi", "bar"):
            return valor / 14.5038
        
        case ("MB", "GB"):
            return valor / 1000
        case ("GB", "MB"):
            return valor * 1000
        case ("GB", "TB"):
            return valor / 1000
        case ("TB", "GB"):
            return valor * 1000
        case ("MB", "TB"):
            return valor / 1_000_000
        case ("TB", "MB"):
            return valor * 1_000_000
        
        case _:
            raise ValueError(f"Erro: Conversão incompatível ou desconhecida de '{origem}' para '{destino}'.")

try:
    valor_in = float(input("Digite o valor: "))
    u_origem = input("Unidade de origem (W, kW, HP, Pa, bar, psi, MB, GB, TB): ").strip()
    u_destino = input("Unidade de destino: ").strip()

    dados_entrada = (valor_in, u_origem, u_destino)
    resultado = converter_unidades(dados_entrada)
    
    print(f"Resultado: {valor_in} {u_origem} = {resultado:.4f} {u_destino}")

except ValueError as e:
    print(e);