import fitz 
def chunking_pdf(chemin_file,taille_chunk=500):
    doc = fitz.open(chemin_file)
    chunks = []
    for numero_page, page in enumerate(doc):
        text = page.get_text()

        for i in range(0, len(text), taille_chunk):
            chunk = text[i:i+taille_chunk]
            chunks.append({"page":numero_page + 1,
                            "content":chunk
            })

    return chunks

chunks = chunking_pdf("Livret Accueil - Valione Services.pdf")

print(chunks[0])
print(f"Nombre de chunks : {len(chunks)}")

    