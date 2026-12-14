TP7_Python_Abdessabour_libouti
*Scénario Exercice 1:
- On souhaite modéliser des entités métiers pouvant bénéficier de fonctionnalités transversales comme l’horodatage ou la validation automatique. L’approche Mixin permet d’injecter ces capacités à la demande, en gardant une organisation claire et modulaire.
  
*Scénario Exercice 2:
- Une entreprise souhaite modéliser des objets métiers (ex. Contrat, Tâche) dotés de comportements optionnels comme : traçabilité, transformation JSON, et journalisation des actions. L’approche mixin permet de composer dynamiquement ces capacités.
  
*Scénario Exercice 3:
- On souhaite modéliser un système de gestion de tâches professionnelles. Chaque tâche doit :
avoir un titre obligatoire validé automatiquement,
enregistrer un historique à chaque modification de son contenu,
afficher un journal pour toute action réalisée sur la tâche (création, mise à jour).
