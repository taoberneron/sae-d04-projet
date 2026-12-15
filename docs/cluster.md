# Cluster de test sae-cluster

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer les VM des nœuds

Chaque nœud est une VM avec Proxmox installé dedans, trois disques et deux cartes réseau.

![fig10-vm301-materiel](img/fig10-vm301-materiel.png)

La VM 301 porte le nœud pve-n1 (1). Le cadre 3 montre ses 4 cœurs en mode host, nécessaire pour faire tourner des VM dedans. Le cadre 4 montre ses trois disques : 32 Go pour le système, deux de 100 Go pour [CEPH](ceph.md). Le cadre 5 montre ses deux cartes : la salle, et le VLAN 99 réservé au cluster.

### 2. Former le cluster

On a créé sae-cluster sur pve-n1, puis joint les autres nœuds un par un.

### 3. Prendre un snapshot avant les tests

Les tests suivants coupent des nœuds exprès. On a pris un snapshot de chaque nœud pour pouvoir revenir en arrière.

![fig12-snapshots](img/fig12-snapshots.png)

Dans les snapshots de pve-n1 (1), le cadre 3 montre le snapshot « avant-tests » du 8 décembre à 08:46, avec la mémoire (RAM : Yes). On pouvait revenir à cet état si un test cassait le nœud.
