# Haute disponibilité

*Auteur : Tao · Dates : 08/12 · Temps passé : 6 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

La VM 900 est confiée au gestionnaire de haute disponibilité de Proxmox. On a coupé brutalement le nœud qui la portait (pve-n2) et mesuré le temps avant qu'elle reparte seule sur un autre nœud.

## Ce qu'on a fait

### 1. Confier la VM à la haute disponibilité

La VM 900 est ajoutée au gestionnaire HA du [cluster](cluster.md).

![fig17-ha](img/fig17-ha.png)

Dans la page HA (1), le cadre 2 montre le quorum OK et le gestionnaire actif sur pve-n1, les autres nœuds en attente. Le cadre 4 montre la VM 900 protégée par la HA : si son nœud tombe, elle repart ailleurs.

### 2. Couper un nœud et chronométrer

On a coupé brutalement pve-n2, qui portait la VM, et noté chaque étape jusqu'à ce que la VM réponde de nouveau.

![frise-ha](img/frise-ha.png)

La frise du test : pve-n2 est coupé à 0 s, la panne est vue à 17 s, le nœud est isolé à 127 s, la VM repart sur pve-n1 à 143 s et répond au ping à 179 s.

## Résultat

| Mesure | Résultat |
|---|---|
| Panne détectée | 17 s |
| Nœud isolé (fencing) | 127 s |
| VM relancée sur pve-n1 | 143 s |
| Coupure vue par le ping | 2 min 59 s |
| Retour à la normale après rallumage | 24 s pour le quorum, 57 s pour [CEPH](ceph.md) |

## Preuves

- Code [Ansible](ansible.md) : [ha](../roles/ha) · [06-ha.yml](../playbooks/06-ha.yml)
