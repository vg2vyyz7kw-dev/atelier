---
titre: "Orchestration : enchaîner les traitements dans le bon ordre, sans les surveiller"
date: "2027-01-02"
rubrique: "data"
theme: "data"
genre: "Notion data"
a_retenir: "Un orchestrateur lance les tâches dans l’ordre des dépendances, réessaie les échecs et montre où la chaîne a cassé."
question: "Dans Airflow, que signifie a >> b entre deux tâches ?"
reponse: "La tâche b dépend de a : elle s’exécute après elle."
sources: [{"titre": "Documentation Apache Airflow", "url": "https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html"}]
---

Chaque nuit, il faut récupérer les courbes de charge, les contrôler, les croiser avec la météo puis calculer les indicateurs. Lancer ces scripts à la main, ou à heures fixes en espérant que le précédent a fini, casse vite.

Un orchestrateur, comme Apache Airflow, décrit tout cela dans un DAG : un graphe de tâches avec un sens et sans boucle. On y déclare quand lancer l’ensemble et qui dépend de qui. En Python, importer >> controler >> calculer signifie que chaque tâche passe après la précédente. schedule="@daily" demande une exécution par jour.

On peut aussi demander de réessayer une tâche qui échoue, par exemple avec retries à 2 si l’API du fournisseur ne répond pas. L’outil garde la trace de chaque exécution, ce qui montre où la chaîne s’est arrêtée. Une relance doit rester sans danger : c’est là que l’idempotence sert.

> **Pour s'en souvenir.** Le planning de chantier : on ne pose pas les cloisons avant l’isolant, et un retard se voit à l’étape précise.

> **Prendre du recul.** Pour un script unique et quotidien, un simple cron suffit souvent : un orchestrateur est un service de plus à installer et maintenir. Et une tâche « réussie » peut avoir produit des données fausses si personne ne les contrôle.
