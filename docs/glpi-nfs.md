# GLPI et partage NFS

*Auteur : Alex*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer srv-debian

Une Debian sans bureau, avec le serveur SSH. Elle porte le partage NFS.

![srv-debian-logiciels](img/serveur2/srv-debian-logiciels.png)

À l'installation de srv-debian, seuls le serveur SSH et les utilitaires sont cochés (en rouge). Pas de bureau graphique sur un serveur.

### 2. Ouvrir GLPI sur srv-docker

GLPI tourne dans Docker et répond dans le navigateur.

![glpi-connexion](img/serveur2/glpi-connexion.png)

La page de connexion de GLPI s'ouvre (en rouge) : le service tourne sur srv-docker.
