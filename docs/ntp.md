# Heure des nœuds (NTP)

*Auteur : Tao · Dates : 08/12 · Temps passé : 5 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Pendant les tests, [CEPH](ceph.md) a signalé un décalage d'horloge entre ses moniteurs. On a fait de [pve-sae](installation-proxmox.md) le serveur d'heure de tous les nœuds. Plus tard, srv-win a aussi pris l'heure sur pve-sae pour la donner au domaine.

## Ce qu'on a fait

### 1. Voir le problème

Après les premiers tests, [CEPH](ceph.md) s'est mis en alerte : les horloges des nœuds avaient jusqu'à 0,9 s d'écart.

### 2. Faire de pve-sae le serveur d'heure

Tous les nœuds prennent maintenant l'heure sur [pve-sae](installation-proxmox.md).

![fig19-heure](img/fig19-heure.png)

Dans la page Time de pve-sae (1), le cadre 2 montre le fuseau Europe/Paris et l'heure du serveur. Tous les nœuds prennent leur heure sur lui.

## Résultat

| Mesure | Résultat |
|---|---|
| Problème | écart de 0,9 s entre moniteurs, limite 0,05 s |
| Correction | tous les nœuds sur [pve-sae](installation-proxmox.md) |
| Effet | pendant les pannes suivantes, l'alerte d'horloge disparaît seule en 34 s au plus |

## Preuves

- Code [Ansible](ansible.md) : [ntp_server](../roles/ntp_server) · [01-ntp.yml](../playbooks/01-ntp.yml)
