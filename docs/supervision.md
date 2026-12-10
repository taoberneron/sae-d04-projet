# Supervision : Prometheus, Grafana et alertes

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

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
