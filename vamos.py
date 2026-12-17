
documento = input("Digite o NIF ou código (9 dígitos): ").strip()

if len(documento) != 9 or not documento.isdigit():
  print("Formato inválido! O documento deve conter exatamente 9 dígitos numéricos.")
else:
  prefixo = documento[0]

  match prefixo:
    case "1" | "2" | "3":
      tipo = "Pessoa Singular"
    case "5":
      tipo = "Pessoa Coletiva (Empresa)"
    case "6":
      tipo = "Administração Pública"
    case _:
      tipo = "Outro / Região Especial"

  soma = (
      int(documento[0]) * 9
      + int(documento[1]) * 8
      + int(documento[2]) * 7
      + int(documento[3]) * 6
      + int(documento[4]) * 5
      + int(documento[5]) * 4
      + int(documento[6]) * 3
      + int(documento[7]) * 2
  )

  resto = soma % 11

  if resto == 0 or resto == 1:
    digito_esperado = 0
  else:
    digito_esperado = 11 - resto

  ultimo_digito = int(documento[8])

  if ultimo_digito == digito_esperado:
    print(f"✅ Documento VÁLIDO! Categoria: {tipo}")
  else:
    print(
        f"❌ Documento INVÁLIDO! Dígito esperado: {digito_esperado}, encontrado:"
        f" {ultimo_digito}."
    )
