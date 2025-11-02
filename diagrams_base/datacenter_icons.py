from diagrams.custom import Custom
import os

# Caminho base absoluto para os ícones
ICON_BASE = os.path.join(os.path.dirname(__file__), "..", "icons")
DATACENTER_PATH = os.path.join(ICON_BASE, "datacenter")


def datacenter_server(label="Server"):
    return Custom(label, os.path.join(DATACENTER_PATH, "server.png"))
