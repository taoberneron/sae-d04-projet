# Hyper-V sur le serveur 2

*Auteur : Alex*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Préparer les disques

Dans l'iLO : un disque pour le système, un RAID 1 pour les VM en service, un RAID 5 pour le reste.

![ilo-avant-raid](img/serveur2/ilo-avant-raid.jpg)

Avant le RAID, l'iLO voit 6 disques et 6 volumes, un par disque (en rouge).

![ilo-raid-volumes](img/serveur2/ilo-raid-volumes.jpg)

Les volumes créés dans l'iLO le 14/12. En rouge : le disque système (MR Volume 1, 960 Go), VM-SECOND en RAID 5 (1,92 To, 3 disques) et VM-ACTIVES en RAID 1 (960 Go, 2 disques).

![hv-alex-disques](img/serveur2/hv-alex-disques.png)

Vu de Windows : D: VM-ACTIVES et E: VM-SECOND en ReFS (1). En bas (2), chaque volume RAID apparaît comme un seul disque.
