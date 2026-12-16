# GLPI et partage NFS

*Auteur : Alex · Dates : 07/12, 08/12, 16/12 · Temps passé : ≈ 2 h 06 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Deux VM de départ portent les services de l'entreprise : srv-docker fait tourner GLPI (inventaire du parc) dans Docker, et srv-debian partage 100 Go en NFS. On les a vérifiées après chaque migration. Le 16 décembre, l'inventaire GLPI a été activé, et une [GPO](domaine-ad-dhcp-gpo.md) du domaine déploie l'agent GLPI sur les postes.

## Ce qu'on a fait

### 1. Créer srv-debian

Une Debian sans bureau, avec le serveur SSH. Elle porte le partage NFS.

![srv-debian-logiciels](img/serveur2/srv-debian-logiciels.png)

À l'installation de srv-debian, seuls le serveur SSH et les utilitaires sont cochés (en rouge). Pas de bureau graphique sur un serveur.

### 2. Ouvrir GLPI sur srv-docker

GLPI tourne dans Docker et répond dans le navigateur.

![glpi-connexion](img/serveur2/glpi-connexion.png)

La page de connexion de GLPI s'ouvre (en rouge) : le service tourne sur srv-docker.

### 3. Remplir l'inventaire

Le 16/12, l'agent GLPI déployé par le domaine envoie l'inventaire du poste PAPA.

![glpi-parc-papa](img/serveur2/glpi-parc-papa.jpg)

Dans Parc, Ordinateurs : le poste PAPA est remonté par l'agent (en rouge), avec son modèle et son système. Le numéro de série est flouté.

![glpi-papa-composants](img/serveur2/glpi-papa-composants.jpg)

La fiche de PAPA : 35 composants (1) et 169 logiciels (2) inventoriés sans saisie à la main.

## Résultat

| Mesure | Résultat |
|---|---|
| srv-docker (.11) | GLPI et sa base MariaDB dans Docker |
| srv-debian (.10) | partage NFS de 100 Go pour la salle |
| Après la migration vers Proxmox | GLPI répond, partage monté, fichiers témoins retrouvés |

Le 16/12, l'agent GLPI a été déployé par une [GPO](domaine-ad-dhcp-gpo.md) du domaine : le poste PAPA est remonté seul dans l'inventaire.
