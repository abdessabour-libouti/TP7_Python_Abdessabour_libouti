import csv
import io
import json
from datetime import datetime


class Horodatable:
    """Mixin fournissant l'horodatage des opérations."""

    def timestamp(self) -> str:
        return datetime.now().isoformat(timespec="seconds")


class Serializable:
    """Mixin de sérialisation/désérialisation JSON."""

    def _donnees_serialisables(self) -> dict:
        # On exclut 'historique' pour éviter les snapshots imbriqués avec datetime
        return {k: v for k, v in self.__dict__.items() if k != "historique"}

    def to_json(self) -> str:
        return json.dumps(self._donnees_serialisables(), ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str: str):
        return cls(**json.loads(json_str))


class ExportCSV:
    """Mixin ajoutant l'export au format CSV."""

    def to_csv(self, delimiter: str = ";", inclure_entete: bool = True) -> str:
        donnees = self._donnees_serialisables() if hasattr(self, "_donnees_serialisables") else self.__dict__
        buffer = io.StringIO()
        writer = csv.writer(buffer, delimiter=delimiter)
        if inclure_entete:
            writer.writerow(donnees.keys())
        writer.writerow(donnees.values())
        return buffer.getvalue().strip()


class Historisable:
    """Mixin conservant l'historique des états avant modification."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.historique = []

    def enregistrer_etat(self):
        snapshot = {k: v for k, v in self.__dict__.items() if k != "historique"}
        self.historique.append((datetime.now(), snapshot))


class Journalisable:
    """Mixin de journalisation horodatée."""

    def journaliser(self, message: str):
        horodatage = self.timestamp() if hasattr(self, "timestamp") else datetime.now().isoformat(timespec="seconds")
        print(f"[Journal | {horodatage}] {message}")


class Contrat(Horodatable, Serializable, ExportCSV, Historisable, Journalisable):
    def __init__(self, id, description):
        super().__init__()
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc


class Commande(Horodatable, Serializable, ExportCSV, Historisable, Journalisable):
    def __init__(self, numero, client_nom, total):
        super().__init__()
        self.numero = numero
        self.client_nom = client_nom
        self.total = total

    def mettre_a_jour_total(self, nouveau_total):
        self.journaliser(f"Mise à jour du total de la commande {self.numero}")
        self.enregistrer_etat()
        self.total = nouveau_total


class Client(Horodatable, Serializable, ExportCSV, Historisable, Journalisable):
    def __init__(self, identifiant, nom, email):
        super().__init__()
        self.identifiant = identifiant
        self.nom = nom
        self.email = email

    def changer_email(self, nouvel_email):
        self.journaliser(f"Changement d'email pour le client {self.identifiant}")
        self.enregistrer_etat()
        self.email = nouvel_email


if __name__ == "__main__":
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print("Contrat JSON :", c.to_json())
    print("Contrat CSV  :\n" + c.to_csv())

    cmd = Commande("CMD-101", "Salma", 149.90)
    cmd.mettre_a_jour_total(129.90)
    print("\nCommande JSON :", cmd.to_json())
    print("Commande CSV  :\n" + cmd.to_csv())

    cli = Client("CL-07", "Yassir", "yassir@exemple.com")
    cli.changer_email("yassir.pro@exemple.com")
    print("\nClient JSON :", cli.to_json())
    print("Client CSV  :\n" + cli.to_csv())