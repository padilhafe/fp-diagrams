from diagrams.custom import Custom
import os

# Caminho base absoluto para os ícones
ICON_BASE = os.path.join(os.path.dirname(__file__), "..", "icons")

# Caminhos Cisco
NETWORK_PATH = os.path.join(ICON_BASE, "network")
DATACENTER_PATH = os.path.join(ICON_BASE, "datacenter")


# Helpers para facilitar criação dos nodes
def network_firewall(label="Firewall"):
    return Custom(label, os.path.join(NETWORK_PATH, "firewall.png"))


def network_router(label="Router"):
    return Custom(label, os.path.join(NETWORK_PATH, "router.png"))


def network_l3switch(label="Layer 3 Switch"):
    return Custom(label, os.path.join(NETWORK_PATH, "layer3switch.png"))


def network_l2switch(label="Layer 2 Switch"):
    return Custom(label, os.path.join(NETWORK_PATH, "layer2switch.png"))


def network_cloud(label="Cloud"):
    return Custom(label, os.path.join(NETWORK_PATH, "cloud.png"))
