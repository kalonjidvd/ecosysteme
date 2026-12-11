from IPython.display import Markdown, display

def afficher_mermaid(chemin):
    with open(chemin, "r", encoding="utf-8") as f:
        mermaid_code = f.read().strip()
    display(Markdown(f"```mermaid\n{mermaid_code}\n```"))
