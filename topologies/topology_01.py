from diagrams import Diagram, Cluster, Edge
from diagrams_base.network_icons import (
    network_router,
    network_l2switch,
    network_l3switch,
    network_firewall,
    network_cloud
)
from diagrams_base.datacenter_icons import (
    datacenter_server
)
from diagrams_base.applications_icons import (
    applications_database,
)

with Diagram(
    "Topologia 01",
    show=False,
    direction="BT",
    filename="topology_01",
    curvestyle="curved"
):
    # Definição dos nós da topologia
    node_internet = network_cloud("Internet")
    node_router = network_router("Router 01")
    node_core_switch = network_l3switch("Core Switch 01")

    # Conexão com a Internet
    (node_internet - Edge(
        label="Uplink",
        color="green",
        style="dashed")
     ) >> node_router

    # Conexões do node_router
    (node_router - Edge(
        label="Downlink",
        color="red",
        style="line")
     ) >> node_core_switch

    with Cluster("Rede Servidores"):
        node_firewall = network_firewall("Firewall 01")

        # Conexões do Firewall
        node_firewall >> node_core_switch

        with Cluster("Switch de Acesso 01"):
            node_access_switch = network_l2switch("Access Switch 01")
            node_server_01 = datacenter_server("Proxmox 01")
            node_server_02 = datacenter_server("Proxmox 02")
            node_server_03 = datacenter_server("Proxmox 03")

            node_access_switch >> node_firewall
            node_access_switch >> node_server_01
            node_access_switch >> node_server_02
            node_access_switch >> node_server_03

        with Cluster("Switch de Acesso 02"):
            node_access_switch = network_l2switch("Access Switch 01")
            node_server_01 = datacenter_server("Proxmox 01")
            node_server_02 = datacenter_server("Proxmox 02")
            node_server_03 = datacenter_server("Proxmox 03")

            node_access_switch >> node_firewall
            node_access_switch >> node_server_01
            node_access_switch >> node_server_02
            node_access_switch >> node_server_03

        with Cluster("Switch de Acesso 03"):
            node_access_switch = network_l2switch("Access Switch 01")
            node_server_01 = datacenter_server("Proxmox 01")
            node_server_02 = datacenter_server("Proxmox 02")
            node_server_03 = datacenter_server("Proxmox 03")
            node_database = applications_database("Database 01")

            node_access_switch >> node_firewall
            node_access_switch >> node_server_01
            node_access_switch >> node_server_02
            node_access_switch >> node_server_03

            (node_server_01 - Edge(
                label="Uplink",
                color="red",
            )) >> node_database
