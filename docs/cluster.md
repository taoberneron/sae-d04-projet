# Cluster de test sae-cluster

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer les VM des nœuds

Chaque nœud est une VM avec Proxmox installé dedans, trois disques et deux cartes réseau.

### 2. Former le cluster

On a créé sae-cluster sur pve-n1, puis joint les autres nœuds un par un.

### 3. Prendre un snapshot avant les tests

Les tests suivants coupent des nœuds exprès. On a pris un snapshot de chaque nœud pour pouvoir revenir en arrière.
