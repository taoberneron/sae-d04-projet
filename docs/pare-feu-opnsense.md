# Pare-feu OPNsense devant les VLAN

*Auteur : Alex · Date : 18/12*

[Retour au rapport](../RAPPORT.md)

Jusqu'ici, gw-hv faisait deux métiers : elle termine les tunnels [VXLAN](sdn-vxlan.md) qui viennent de [pve-sae](installation-proxmox.md), et elle sert aussi de passerelle aux trois VLAN (10.10.110.254, 10.10.120.254, 10.10.130.254) avec quelques règles nftables. On a séparé les deux. gw-hv ne fait plus que le transport (les tunnels et les ponts). Le routage et la sécurité passent à une VM OPNsense, fw-opnsense, sur [HV-ALEX](hyper-v.md). Les règles se lisent et se changent dans une interface web, et chaque blocage est journalisé.

## Ce qu'on a fait

### 1. Placer le pare-feu

fw-opnsense est une VM [Hyper-V](hyper-v.md) de génération 1 sur HV-ALEX (2 vCPU, 4 Go de RAM, disque de 32 Go sur D:, démarrage automatique avec l'hôte). On l'a mise sur HV-ALEX parce que les trois VLAN y arrivent déjà en trunk par le vSwitch interne SAE-trunk : il suffit d'y brancher une carte. Rien ne change sur [pve-sae](installation-proxmox.md) ni dans la zone [SDN](sdn-vxlan.md) saez.

| Carte | vSwitch | Rôle | Adresse |
|---|---|---|---|
| hn0 | vSwitch-SAE | WAN, réseau de la salle | 10.202.67.22/16, passerelle 10.202.255.254, DNS 10.202.67.12 |
| hn1 | SAE-trunk, en trunk 110, 120, 130 | porte les trois VLAN | aucune |
| vlan0.110 | sur hn1 | VLAN 110 SERVEURS | 10.10.110.254/24, MTU 1450 |
| vlan0.120 | sur hn1 | VLAN 120 CLIENTS | 10.10.120.254/24, MTU 1450 |
| vlan0.130 | sur hn1 | VLAN 130 ADMIN | 10.10.130.254/24, MTU 1450 |

Le chemin d'un paquet d'un client du VLAN 120 : VM sur pve-sae, tunnel VXLAN, pont br120 de gw-hv, VLAN 120 de SAE-trunk, puis fw-opnsense. Le MTU reste à 1450 à cause du tunnel.

### 2. Installer OPNsense sans clic

On a pris OPNsense 26.7, l'image « nano » du miroir officiel (somme SHA256 vérifiée avec le fichier de sommes du miroir). Cette image est un système déjà installé : on l'a convertie en disque VHDX, agrandie à 32 Go, et la VM a démarré directement dessus. La console est sur le port série COM1, relié à un canal nommé de HV-ALEX : on l'a pilotée par un petit script PowerShell, sans écran. Ensuite, tout s'est fait en SSH avec une clé (le mot de passe root par défaut a été changé, il est rangé hors du dépôt).

Réglages de départ : déchargements matériels coupés (somme de contrôle, TSO, LRO), comme le conseille OPNsense sous Hyper-V, et cases « bloquer les réseaux privés » et « bloquer les bogons » décochées sur le WAN, car la salle est elle-même en 10.202.0.0/16. On a aussi coupé le reply-to : sinon OPNsense renvoie ses réponses à la passerelle de la salle au lieu de répondre directement aux serveurs du même réseau, et les connexions SSH n'aboutissaient pas.

### 3. Écrire les règles

| Interface | Règle | Pourquoi |
|---|---|---|
| VLAN 120 | vers srv-win (10.202.67.12) : DNS 53, Kerberos 88 et 464, [NTP](ntp.md) 123, RPC 135 et 49152 à 65535, LDAP 389, LDAPS 636, SMB 445, ping | les postes doivent joindre le domaine |
| VLAN 120 | vers 10.10.110.0/24 et 10.10.130.0/24 : bloqué et journalisé | un client ne doit pas atteindre les serveurs ni l'administration |
| VLAN 120 | vers le reste : autorisé | Internet et la salle |
| VLAN 130 | tout autorisé | réseau d'administration |
| VLAN 110 | vers 10.10.130.0/24 : bloqué et journalisé, le reste autorisé | les serveurs n'administrent pas |
| WAN | SSH et HTTPS vers le pare-feu depuis 10.202.67.0/24 seulement | interface web réservée aux serveurs et aux VLAN |
| WAN | réponses DHCP de srv-win vers le relais, ping, serveurs 10.202.67.0/24 vers les VLAN | comme avant sur gw-hv |

NAT sortant en mode hybride : les VLAN (10.10.0.0/16) sortent avec l'adresse du WAN, sauf vers 10.202.67.0/24. srv-win voit donc la vraie adresse des clients, ce qui compte pour le DNS et le journal du DC.

### 4. Relayer le DHCP

Le relais DHCP d'OPNsense écoute sur le VLAN 120 et transmet à srv-win (10.202.67.12), qui garde l'étendue 10.10.120.0/24. On l'a allumé seulement au moment de la bascule, pour ne pas avoir deux relais en même temps.

### 5. Basculer, et savoir revenir en arrière

On a d'abord tout testé avec des adresses en .253, sans conflit avec gw-hv. Puis la bascule :

1. sur gw-hv, copie de la configuration réseau, du relais et des règles nftables dans /root/avant-opnsense/, avec un script RETOUR-ARRIERE.sh ;
2. sur gw-hv, retrait des adresses .254 et arrêt du relais DHCP (les tunnels et les ponts restent) ;
3. sur OPNsense, passage des trois VLAN de .253 à .254 et mise en route du relais ;
4. sur srv-win, la route persistante 10.10.0.0/16 passe de 10.202.67.21 (gw-hv) à 10.202.67.22 (OPNsense).

Retour arrière : lancer /root/avant-opnsense/RETOUR-ARRIERE.sh sur gw-hv, remettre les VLAN d'OPNsense en .253 sans relais, et remettre la route de srv-win vers 10.202.67.21. Il faut quelques minutes.

### 6. Tester avec un vrai client

Un client de test branché sur le pont br120 de gw-hv (un espace de noms réseau, supprimé après les tests) a fait les mêmes gestes qu'un poste du VLAN 120.

![fig37-opnsense](img/fig37-opnsense.png)

Dans Firewall, Log Files, Live View, filtré sur le client 10.10.120.50 : chaque ping vers 10.10.110.10 arrive sur l'interface VLAN120 et est bloqué (lignes rouges) par la règle « VLAN120 vers 110 et 130 : interdit ».

## Résultat

| Mesure | Résultat |
|---|---|
| Bail DHCP par le relais | 10.10.120.50 donné par srv-win, passerelle 10.10.120.254, DNS 10.202.67.12, domaine [taoalex.lan](domaine-ad-dhcp-gpo.md) |
| Ping du client vers sa passerelle 10.10.120.254 | 3 sur 3, 1,3 ms en moyenne |
| Ping du client vers srv-win | 4 sur 4, 2,1 ms en moyenne |
| LDAP 389, SMB 445, Kerberos 88 vers srv-win | ouverts |
| Nom srv-win.taoalex.lan | résolu en 10.202.67.12 par le DNS du DC |
| Paquet de 1 450 octets sans fragmentation | passe |
| Client 120 vers 10.10.110.x et 10.10.130.254 | refusé (0 sur 3), visible dans le journal en direct |
| Sortie vers la salle (10.202.255.254) | 3 sur 3, 2,7 ms |
| Sortie vers Internet | ping 1.1.1.1 en 26,6 ms, HTTPS répond en 0,18 s |
| Adresse vue par srv-win | la vraie adresse du client (pas de NAT vers les serveurs) |

Limites : on n'a pas pu tester depuis une VM de [pve-sae](installation-proxmox.md) sans toucher au serveur de Tao, donc le client de test était branché côté gw-hv, sur le même pont que le tunnel. Le chemin jusqu'à pve-sae reste celui des tunnels déjà validés. OPNsense est seul : s'il tombe, les trois VLAN perdent leur passerelle jusqu'au retour arrière (pas de deuxième pare-feu en CARP). Il est en 26.7, la mise à jour vers la dernière version mineure reste à faire depuis l'interface. Les règles du VLAN 110 et 130 sont larges : à resserrer quand on saura quelles VM y vivent.

## Preuves

- Capture : [fig37-opnsense](img/fig37-opnsense.png)
- Pages liées : [sdn-vxlan](sdn-vxlan.md) (les tunnels de gw-hv) · [domaine-ad-dhcp-gpo](domaine-ad-dhcp-gpo.md) (le DHCP de srv-win)
