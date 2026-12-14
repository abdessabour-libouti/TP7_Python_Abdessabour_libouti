import copy
import datetime


class ValidationMixin:
    """Mixin vérifiant que le titre est toujours renseigné et non vide."""

    def valider_titre(self, titre: str) -> str:
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Le titre de la tâche est obligatoire et ne peut pas être vide.")
        return titre.strip()


class HistoriqueMixin:
    """Mixin enregistrant chaque version antérieure de la description."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._historique_descriptions: list[dict] = []

    def enregistrer_version_description(self, ancienne_description: str, date_modification: datetime.datetime | None = None) -> None:
        if not hasattr(self, "_historique_descriptions"):
            self._historique_descriptions = []

        horodatage = date_modification or datetime.datetime.now()
        self._historique_descriptions.append({
            "date": horodatage,
            "description": copy.deepcopy(ancienne_description),
        })

    def afficher_historique(self) -> None:
        historique = getattr(self, "_historique_descriptions", [])
        titre_tache = getattr(self, "titre", "Tâche")
        print(f"Historique des descriptions pour '{titre_tache}' ({len(historique)} version(s) antérieure(s)) :")
        if not historique:
            print("  - Aucune version antérieure enregistrée.")
            return

        for idx, entree in enumerate(historique, start=1):
            date_str = entree["date"].strftime("%Y-%m-%d %H:%M:%S")
            print(f"  {idx}. [{date_str}] {entree['description']}")


class JournalisationMixin:
    """Mixin affichant dans la console une trace horodatée des actions."""

    def journaliser(self, action: str, detail: str = "") -> None:
        maintenant = datetime.datetime.now()
        suffixe = f" — {detail}" if detail else ""
        print(f"[JOURNAL | {maintenant:%Y-%m-%d %H:%M:%S}] {action}{suffixe}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    """Classe principale représentant une tâche professionnelle composée via mixins."""

    def __init__(self, titre: str, description: str, date_creation: datetime.datetime | None = None):
        super().__init__()
        self.titre = self.valider_titre(titre)
        self.description = copy.deepcopy(description)
        self.date_creation = date_creation or datetime.datetime.now()
        self.journaliser("Création", f"Titre='{self.titre}' (créée le {self.date_creation:%Y-%m-%d %H:%M:%S})")

    def mettre_a_jour(self, description: str) -> None:
        """Met à jour la description tout en conservant l'ancienne version et en journalisant."""
        self.titre = self.valider_titre(self.titre)
        ancienne_version = copy.deepcopy(self.description)
        self.enregistrer_version_description(ancienne_version)
        self.description = copy.deepcopy(description)
        self.journaliser("Mise à jour", f"Description modifiée pour '{self.titre}'")


if __name__ == "__main__":
    tache = Tache("Rédiger rapport sécurité", "Version initiale du rapport d'audit.")
    tache.mettre_a_jour("Ajout des résultats de scan et recommandations.")
    tache.mettre_a_jour("Relecture finale et mise en forme.")

    print(f"\nDescription actuelle : {tache.description}\n")
    tache.afficher_historique()

    # Vérification de la validation du titre vide
    try:
        Tache("   ", "Description sans titre")
    except ValueError as err:
        print(f"\nErreur de validation capturée : {err}")