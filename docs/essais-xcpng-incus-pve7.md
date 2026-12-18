# Essais de XCP-ng, Incus et de la mise à jour Proxmox 7 vers 9

*Auteur : Alex · Dates : 11/12 · Temps passé : ≈ 2 h 00 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Pour comparer les hyperviseurs sur des faits, on a installé XCP-ng et Incus, et testé la mise à jour d'un vieux Proxmox 7.4 jusqu'à la 9.3. Les trois tournent dans des VM de [pve-sae](installation-proxmox.md), sur un réseau isolé.

## Ce qu'on a fait

### 1. Installer XCP-ng

XCP-ng 8.3 s'installe sans intervention, dans une VM de [pve-sae](installation-proxmox.md), sur un réseau isolé.

![xcpng-installe](img/serveur2/xcpng-installe.png)

L'écran de XCP-ng après l'installation automatique : la version 8.3 (1) et son adresse 10.30.0.4 sur le réseau isolé (2).

### 2. Tester Incus et la mise à jour Proxmox

Ces deux essais ont été faits en ligne de commande. Le tableau ci-dessous donne les durées mesurées.

## Résultat

| Mesure | Résultat |
|---|---|
| XCP-ng 8.3 | installé tout seul en 5 min 45 s |
| Incus | un conteneur Debian 13 démarre en 15 s |
| Proxmox 7.4 vers 8.4 vers 9.3 | 5 min 33 s puis 6 min 07 s, environ 1 h en tout avec les problèmes |

On ne peut pas sauter de la 7 à la 9. Les problèmes venaient des anciens dépôts Debian, des cartes réseau renommées, de [cloud-init](modeles-cloud-init-packer.md) et de l'heure. XCP-ng fait la même chose que Proxmox avec un support plus cher ; Incus est léger mais récent.
