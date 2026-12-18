# ESXi et vCenter sur le serveur 2

*Auteur : Alex · Dates : 07/12, 08/12 · Temps passé : ≈ 6 h 46 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Le sujet part d'un serveur VMware. On a installé un ESXi sur le serveur 2, puis le vCenter fourni par le prof (8.0.1). Ce vCenter refusait l'ESXi 8.0.3 installé au départ : on a mis les VM à l'abri sur un autre disque, réinstallé l'ESXi en 8.0.1, puis remis les VM. Le vCenter a été déployé depuis srv-docker, car le VPN était trop lent pour envoyer ses 8 Go.

## Ce qu'on a fait

### 1. Installer l'ESXi 8.0.1

L'installation se fait à distance, par la console de l'iLO du serveur 2.

![esxi-choix-disque](img/serveur2/esxi-choix-disque.png)

L'installeur de l'ESXi 8.0.1 (2) ouvert dans la console de l'iLO. Le cadre 1 est le disque choisi pour le système. Les autres disques gardent les VM.

### 2. Lui donner son adresse

Dans l'écran de l'ESXi, on fixe le nom et l'adresse de gestion. On active aussi le SSH.

![esxi-dcui-reseau](img/serveur2/esxi-dcui-reseau.png)

Dans le menu de gestion de l'ESXi (2), le cadre 1 montre le nom esxi-alex et l'adresse fixe 10.202.67.2.

### 3. Remettre les VM

Les VM mises à l'abri sont réenregistrées depuis le disque datastore2, puis redémarrées.

![esxi-vm-a-reenregistrer](img/serveur2/esxi-vm-a-reenregistrer.png)

Juste après le réenregistrement (2), srv-docker et srv-win sont en erreur (1) : leur version de matériel virtuel était trop récente pour l'ESXi 8.0.1.

![esxi-vm-demarrees](img/serveur2/esxi-vm-demarrees.png)

Après avoir baissé la version de matériel, les deux VM sont normales (1). Les tâches du cadre 2 montrent leur démarrage à 10:53.

### 4. Rattacher l'ESXi au vCenter

Le vCenter du prof gère maintenant l'hôte du serveur 2.

![vcenter-hote-esxi](img/serveur2/vcenter-hote-esxi.jpg)

Dans le vCenter, le cadre 1 montre le centre de données DC-SAE et l'hôte 10.202.67.2. Le cadre 2 confirme la version : ESXi 8.0.1.

## Résultat

| Mesure | Résultat |
|---|---|
| Mise à l'abri des VM (144 Go) | 11 min |
| Réinstallation de l'ESXi 8.0.1 | environ 6 min |
| Déploiement du vCenter | 14 min |
| VM remises dans l'ESXi | srv-docker et srv-win, adresses MAC gardées |

Les VM créées sur l'ESXi 8.0.3 avaient une version de matériel virtuel trop récente pour le 8.0.1. On l'a baissée à la main dans leur configuration, et elles ont redémarré sans erreur.
