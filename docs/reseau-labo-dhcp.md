# Réseau du labo : DHCP sur les VLAN 10 et 20

*Auteur : Tao · Dates : 07/12 · Temps passé : 11 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Le DHCP est interdit sur le réseau de la salle. On a donc monté un petit labo isolé sur vmbr1 : le conteneur lab-dhcp distribue des adresses sur les VLAN 10 et 20, et le conteneur lab-client vérifie qu'il en reçoit une sans voir la salle.

## Ce qu'on a fait

### 1. Créer le serveur DHCP du labo

Le conteneur lab-dhcp a une patte sur la salle et une patte dans chaque VLAN du labo.

![fig09-ct200-reseau](img/fig09-ct200-reseau.png)

Le conteneur lab-dhcp (1) a trois cartes réseau (cadre 4). eth0 est sur la salle, en 10.202.67.13. eth1 et eth2 sont sur vmbr1, dans les VLAN 10 et 20, avec les adresses 192.168.10.1 et 192.168.20.1 qui servent de serveur DHCP.

### 2. Vérifier avec un client

Le conteneur lab-client est branché seulement sur le labo. Il doit recevoir une adresse du labo et ne pas voir la salle.

![fig09c-ct201-taches](img/fig09c-ct201-taches.png)

L'historique des tâches du client de test lab-client (1). Les lignes du cadre 2 sont les premiers essais, avec un avertissement. La ligne 3 est l'essai réussi : le client reçoit son adresse du labo.

## Résultat

| Mesure | Résultat |
|---|---|
| lab-dhcp (CT 200) | 10.202.67.13 sur la salle, 192.168.10.1 et 192.168.20.1 sur le labo |
| lab-client (CT 201) | bail reçu sur le VLAN 20, aucune sortie vers la salle |
| Durée | 1 min de la création au premier bail |

## Preuves

- Code [Ansible](ansible.md) : [lab_dhcp](../roles/lab_dhcp) · [09-lab-dhcp.yml](../playbooks/09-lab-dhcp.yml)
