# Schéma Isomesh

*Auteur : Tao · Dates : 14/12, 16/12 · Temps passé : ≈ 45 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Le sujet demandait un schéma de l'infrastructure avec Isomesh. Il tourne dans Docker sur [srv-monitor](supervision.md). Le schéma part de l'inventaire réel, puis on y a ajouté le serveur 2, le domaine et un poste client.

## Ce qu'on a fait

### 1. Relever le réseau

Isomesh a d'abord relevé tout seul les machines du réseau du serveur 1.

![fig28b-isomesh-scan](img/fig28b-isomesh-scan.png)

Le relevé automatique du réseau (1), fait avec Nmap. Le cadre 2 montre les machines trouvées dans 10.202.67.0/24, le cadre 3 en donne le nombre (15). Le cadre 4 : 0 erreur.

### 2. Dessiner le schéma

On a fait le premier schéma à partir de cet inventaire.

![fig28-isomesh](img/fig28-isomesh.png)

Le premier schéma Isomesh, fait le 14/12 à partir de l'inventaire du serveur 1 (1). Le cadre 2 compte 23 éléments, 22 liaisons et 4 zones. Le cadre 3 montre les outils : inventaire, plan IP, baies, documentation.

### 3. Ajouter le serveur 2

Le 16/12, on a ajouté [HV-ALEX](hyper-v.md), ses VM et les trois réseaux communs.

![20261216-0809_isomesh-serveurs-1-et-2](img/20261216-0809_isomesh-serveurs-1-et-2.png)

Le schéma du 16/12 au matin : le serveur 1 et ses VM, le serveur 2 (HV-ALEX) et ses VM, et les trois réseaux communs SERVEURS, CLIENTS et ADMIN.

### 4. Ajouter le domaine et un poste client

![20261216-1410_isomesh-papa-srv-debian](img/20261216-1410_isomesh-papa-srv-debian.png)

Le même schéma l'après-midi : le poste d'Alex est ajouté dans le VLAN 120 CLIENTS, avec le domaine [taoalex.lan](domaine-ad-dhcp-gpo.md).

## Résultat

| Mesure | Résultat |
|---|---|
| Schéma du 16/12 | 7 zones, 35 liaisons, 0 erreur |
| Conteneur | lecture seule, droits réduits, 512 Mo au plus |
