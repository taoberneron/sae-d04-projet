# Migration à chaud

*Auteur : Tao · Dates : 08/12 · Temps passé : ≈ 4 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

La VM 900 est passée de pve-n1 à pve-n2 sans s'arrêter. Un ping toutes les 0,2 s a mesuré la coupure vue de l'extérieur.

## Ce qu'on a fait

### 1. Lancer la migration

On déplace la VM 900 de pve-n1 vers pve-n2 pendant qu'un ping tourne dessus toutes les 0,2 s.

![fig16-migrer](img/fig16-migrer.png)

On lance la migration de la VM 900 (1) de pve-n1 vers pve-n2 (2). Le cadre 3 montre le mode Online : la VM reste allumée pendant le déplacement.

### 2. Vérifier dans l'historique

La migration apparaît dans les tâches de la VM, terminée OK.

![fig17b-taches-900](img/fig17b-taches-900.png)

L'historique des tâches de la VM 900. On y retrouve le 7/12 sa création (3), le 8/12 la migration à chaud (2) et les tests du matin (4), puis la sauvegarde de nuit chaque jour à 02:00 (5).

## Résultat

| Mesure | Résultat |
|---|---|
| Durée totale | 10,8 s |
| Arrêt de la VM mesuré par Proxmox | 11 ms |
| Mémoire copiée | 745 Mio, à 512 Mio/s |
| Vu par le ping | 4 réponses perdues sur 62, soit environ 0,8 s |
