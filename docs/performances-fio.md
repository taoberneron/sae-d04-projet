# Performances des disques (fio)

*Auteur : Tao · Dates : 08/12 · Temps passé : 54 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

On a lancé les mêmes tests fio sur trois disques de VM : ZFS avec le pilote VirtIO, ZFS en SATA émulé, et [CEPH](ceph.md). Le but était de chiffrer l'écart entre les pilotes et le coût du stockage partagé.

## Ce qu'on a fait

### 1. Mesurer les petites opérations

Le même test fio, en blocs de 4 ko au hasard, lancé sur les trois disques.

![20261208-1135_iops-4k](img/20261208-1135_iops-4k.png)

Nombre d'opérations par seconde en petits blocs de 4 ko. Plus la barre est haute, mieux c'est. ZFS avec VirtIO est loin devant ; [CEPH](ceph.md) est le plus bas.

### 2. Mesurer le débit

Le même test en gros blocs de 1 Mo, à la suite.

![20261208-1135_debit-1M](img/20261208-1135_debit-1M.png)

Débit en gros blocs de 1 Mo. Les deux ZFS sont proches en lecture ; CEPH est environ trois fois plus lent.

### 3. Mesurer le temps de réponse

![20261208-1135_latence-p99](img/20261208-1135_latence-p99.png)

Temps de réponse des 1 % de requêtes les plus lentes. Plus la barre est basse, mieux c'est.

## Résultat

| Mesure | Résultat |
|---|---|
| ZFS, VirtIO | 136 540 IOPS en lecture, 85 640 en écriture |
| ZFS, SATA émulé | 32 251 et 28 284 IOPS |
| [CEPH](ceph.md), VirtIO | 19 768 et 4 440 IOPS |
| Pendant les tests | CEPH toujours sain, aucun ping perdu |

VirtIO est environ 4 fois plus rapide que le SATA émulé : les VM Windows migrées doivent recevoir ce pilote. [CEPH](ceph.md) est bas ici parce que ses trois nœuds tournent sur le même serveur physique.
