def adicionar_item(lista: list[str], item: str) -> list[str]:
    """Adiciona um item não vazio à lista de compras e retorna a lista atualizada."""
    item_limpo = item.strip()
    if item_limpo:
        lista.append(item_limpo)
    return lista


def main() -> None:
    titulo = "Lista de Compras"
    compras: list[str] = ["Arroz", "Feijão", "Café"]

    print(f"=== {titulo} ===")
    novo_item = input("Digite um novo item para adicionar: ")
    adicionar_item(compras, novo_item)

    for indice, item in enumerate(compras, start=1):
        print(f"{indice}. {item}")


if __name__ == "__main__":
    main()
