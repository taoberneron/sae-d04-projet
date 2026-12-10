# Supervision : Prometheus, Grafana et alertes

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Relever les machines avec Prometheus

Prometheus, sur srv-monitor, interroge chaque machine toutes les 15 s.

![fig26-prometheus](img/fig26-prometheus.png)

La page Targets de Prometheus (1). Chaque ligne est une machine ou un service relevé. Les cadres 2 et 3 montrent qu'ils sont tous UP : alertmanager 1/1, ceph 3/3, node 11/11.
