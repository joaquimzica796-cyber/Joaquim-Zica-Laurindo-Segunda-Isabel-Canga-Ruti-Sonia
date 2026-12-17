nif = input("Digite o NIF (9 digitos):").strip()
if len(nif) == 9 and nif.isdigit():
    match nif[0]:
     case "1" | "2":
          tipo = "Pessoa Singular".
     case "5":
          tipo = "Pessoa Coletiva (Empresa)"
     case "6":
          tipo = "Administracao Publica"
     case _:
          tipo = "Outra / Regiao Especial"
          somo = (
              C * 9 +

          )