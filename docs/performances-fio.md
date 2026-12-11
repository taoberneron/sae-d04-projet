# Performances des disques (fio)

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Mesurer les petites opérations

Le même test fio, en blocs de 4 ko au hasard, lancé sur les trois disques.

![20261208-1135_iops-4k](img/20261208-1135_iops-4k.png)

Nombre d'opérations par seconde en petits blocs de 4 ko. Plus la barre est haute, mieux c'est. ZFS avec VirtIO est loin devant ; [CEPH](ceph.md) est le plus bas.
