# CEPH : stockage partagé et pannes

*Auteur : Tao · Dates : 07/12, 08/12 · Temps passé : 21 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

CEPH répartit les disques des VM sur les trois premiers nœuds, avec trois copies de chaque donnée (3 moniteurs, 6 disques OSD, pool vm-ceph). On a cassé un disque, puis un nœud entier, en gardant un ping sur la VM de test 900 pendant tout le test.

## Ce qu'on a fait

### 1. Monter CEPH

On a installé CEPH sur les trois premiers nœuds : 3 moniteurs, et 2 disques (OSD) par nœud.

![fig14-osd](img/fig14-osd.png)

La liste des OSD (1). Le cadre 2 montre les 6 disques, deux par nœud (pve-n1, pve-n2, pve-n3), tous up et in.

### 2. Créer le pool des VM

Le pool vm-ceph garde trois copies de chaque donnée.

![fig15-pools](img/fig15-pools.png)

Dans les pools (1), le cadre 2 montre vm-ceph en 3/2 : chaque donnée est écrite 3 fois, et le pool continue à marcher tant qu'il en reste 2.

### 3. Casser un disque, puis un nœud

Pendant qu'un ping tournait sur la VM de test 900, on a arrêté le disque osd.4, puis coupé tout le nœud pve-n3.

![fig18-osd-panne](img/fig18-osd-panne.png)

Pendant le test de panne, on sélectionne osd.4 sur pve-n3 (1) et on l'arrête. Les autres disques restent up : CEPH continue à servir les données avec les copies restantes.

## Résultat

| Mesure | Résultat |
|---|---|
| Panne d'un disque | vue en 2 s au plus, données recopiées seules, retour à la normale en 21 s |
| Panne d'un nœud | le [cluster](cluster.md) tient à 2 nœuds sur 3, retour à la normale 55 s après le rallumage |
| Écriture pendant les pannes | environ 750 Mo/s |
| Ping de la VM 900 pendant tout le test | 4 317 sur 4 317, aucune perte |

## Preuves

- Code [Ansible](ansible.md) : [ceph](../roles/ceph) · [04-ceph.yml](../playbooks/04-ceph.yml)
