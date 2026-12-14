from abc import ABC, abstractmethod
from datetime import datetime
import json


class Horodatable:
    def horodatage(self):
        maintenant = datetime.now().isoformat(timespec="seconds")
        print(f"[LOG] Action à {maintenant}")
        return maintenant


class Validable:
    def valider(self):
        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")
        print("Validation OK")


class Serializable(ABC):
    """Mixin abstrait ajoutant la sérialisation JSON."""

    @abstractmethod
    def to_dict(self) -> dict:
        """Retourne un dictionnaire représentant l'objet."""
        pass

    def to_json(self, indent: int = 2) -> str:
        """Convertit l'objet en chaîne JSON."""
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=indent)


class Historisable(ABC):
    """Mixin abstrait conservant l'historique des actions effectuées."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.historique: list[dict] = []

    @abstractmethod
    def resume_etat(self) -> str:
        """Retourne un résumé textuel de l'état actuel de l'objet."""
        pass

    def enregistrer_action(self, action: str) -> None:
        if not hasattr(self, "historique"):
            self.historique = []
        self.historique.append({
            "date": datetime.now().isoformat(timespec="seconds"),
            "action": action,
            "etat": self.resume_etat(),
        })

    def afficher_historique(self) -> None:
        print(f"Historique ({len(self.historique)} entrée(s)) :")
        for entree in self.historique:
            print(f"  - [{entree['date']}] {entree['action']} -> {entree['etat']}")


class Document(Horodatable, Validable, Serializable, Historisable):
    def __init__(self, titre, contenu):
        super().__init__()
        self.titre = titre
        self.contenu = contenu
        self.enregistrer_action("Création du document")

    def resume_etat(self) -> str:
        return f"Document(titre='{self.titre}', longueur_contenu={len(self.contenu)})"

    def to_dict(self) -> dict:
        return {
            "titre": self.titre,
            "contenu": self.contenu,
        }

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.enregistrer_action("Sauvegarde du document")
        print(f"Document '{self.titre}' sauvegardé.")


if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")
    doc.sauvegarder()
    print("\nJSON :")
    print(doc.to_json())
    print()
    doc.afficher_historique()