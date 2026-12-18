# Supervision : Prometheus, Grafana et alertes

*Auteur : Tao · Dates : du 07/12 au 16/12 · Temps passé : ≈ 54 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

La VM srv-monitor relève l'état des Proxmox, de [CEPH](ceph.md) et des VM avec Prometheus, et l'affiche dans Grafana. Quand un service tombe, Alertmanager envoie un mail sur [srv-mail](serveur-mail-pki.md). Le 16 décembre, on a ajouté les trois machines Windows du serveur 2, leurs alertes dans Grafana, et l'état matériel des deux serveurs lu dans les iLO.

## Ce qu'on a fait

### 1. Relever les machines avec Prometheus

Prometheus, sur srv-monitor, interroge chaque machine toutes les 15 s.

![fig26-prometheus](img/fig26-prometheus.png)

La page Targets de Prometheus (1). Chaque ligne est une machine ou un service relevé. Les cadres 2 et 3 montrent qu'ils sont tous UP : alertmanager 1/1, ceph 3/3, node 11/11.

### 2. Afficher dans Grafana

Grafana transforme ces relevés en tableaux.

![fig25-grafana](img/fig25-grafana.png)

Le tableau Grafana « Proxmox via Prometheus » (1) pour le [cluster](cluster.md) (2). Le cadre 3 liste les VM : test-ha tourne, les autres sont arrêtées. Le cadre 4 montre l'historique du processeur sur 6 heures.

![fig25b-grafana-node](img/fig25b-grafana-node.png)

Le tableau « Node Exporter » (1) pour la machine kvm-nu (2). Le cadre 3 donne son état en direct : 8 cœurs, 16 Gio de mémoire, allumée depuis une semaine. Le cadre 4 montre l'usage du processeur dans le temps.

![fig25c-grafana-ceph](img/fig25c-grafana-ceph.png)

Le tableau [CEPH](ceph.md) (1). Le cadre 2 montre HEALTHY. Le cadre 3 donne la capacité du cluster (644 Go). Le cadre 4 montre 6 OSD sur 6 en service et 0 en panne.

### 3. Écrire les règles d'alerte

Une règle dit quand il faut alerter : une machine qui ne répond plus, CEPH pas sain, un disque plein.

![fig26b-regles](img/fig26b-regles.png)

Les règles d'alerte du groupe sae-serveur1 (1). Le cadre 2 montre la règle CibleInjoignable : si une machine ne répond plus pendant 1 minute, l'alerte part. Le cadre 3 montre son état OK.

![fig27-alertes](img/fig27-alertes.png)

La page Alerts (1). Les quatre règles du cadre 3 (CEPH pas sain, cible injoignable, disque plein à 85 %, nœud Proxmox tombé) sont toutes au repos : aucune alerte en cours.

### 4. Recevoir l'alerte par mail

Alertmanager envoie le mail à srv-mail (voir [serveur mail](serveur-mail-pki.md)).

### 5. Ajouter les machines Windows

Le 16/12, les trois machines Windows du serveur 2 sont entrées dans la supervision.

![20261216-1336_prometheus-cibles-windows](img/20261216-1336_prometheus-cibles-windows.png)

Dans Prometheus, le job windows : [HV-ALEX](hyper-v.md), srv-win et srv-veeam, les trois machines Windows du serveur 2, sont UP.

### 6. Relever l'état matériel de l'iLO du serveur 1

Le 18/12, on a créé dans l'iLO du serveur 1 (10.202.0.128) un compte `supervision` qui n'a que le droit « Login », puis on l'a enregistré sur srv-monitor. Le job ilo de Prometheus lit l'iLO par idrac_exporter. La cible du serveur 1 est passée UP au relevé de 11:26:46. Celle du serveur 2 (10.202.0.130) reste DOWN (HTTP 500), car son iLO n'a pas encore de compte de supervision.

| Élément | Valeur relevée |
|---|---|
| Machine | HPE ProLiant DL360 Gen10 Plus, iLO 5 v3.20 |
| Températures | air entrant 26 °C, CPU 1 et 2 à 40 °C (boîtiers 51 et 49 °C), mémoire 35 à 36 °C ; les plus chaudes : carte réseau LOM 68 °C et BMC 66 °C |
| Ventilateurs | 7 sur 7 OK, tous à 27 % |
| Alimentations | n° 1 OK, 225 V en entrée, 243 W fournis ; n° 2 `Critical`, 0 V en entrée |
| Stockage et batterie | contrôleur HPE MR416i-a OK, cache de 4 Gio OK (il porte l'état de la batterie, à 31 °C), 6 SSD SAS de 960 Go OK |
| État global | `Warning` |

L'alimentation n° 2 ne reçoit pas de courant. Les alertes Grafana « iLO - alimentation en panne » et « iLO - état global dégradé » se sont donc déclenchées dès la première mesure : la supervision a signalé un vrai défaut.

![20261218_prometheus-cibles-ilo](img/20261218_prometheus-cibles-ilo.png)

Dans Prometheus, page Targets, le job ilo : le serveur 1 est UP, le serveur 2 est DOWN.

## Résultat

| Mesure | Résultat |
|---|---|
| Cibles suivies le 16/12 | 24 sur 24, dont les 3 machines Windows |
| Alerte après la coupure d'un service | 87 s |
| Mail d'alerte | reçu 98 s après la coupure |
| Alerte Windows dans Grafana | mail reçu 30 s après le déclenchement |
| iLO du serveur 1 le 18/12 | cible UP, alimentation n° 2 en panne détectée à la première mesure |

## Preuves

- Code [Ansible](ansible.md) : [monitoring](../roles/monitoring) · [07-monitoring.yml](../playbooks/07-monitoring.yml) · [13-supervision-cibles.yml](../playbooks/13-supervision-cibles.yml)
