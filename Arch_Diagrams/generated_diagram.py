from diagrams import Diagram, Cluster, Edge
from diagrams.azure.network import VirtualNetworks, Subnets, Firewall, NetworkSecurityGroupsClassic, RouteTables, FrontDoors, ApplicationGateway, PrivateEndpoint
from diagrams.azure.compute import AppServices, FunctionApps
from diagrams.azure.integration import ServiceBus
from diagrams.azure.database import SQLServers, SQLDatabases
from diagrams.azure.storage import StorageAccounts
from diagrams.azure.security import KeyVaults
from diagrams.azure.analytics import LogAnalyticsWorkspaces
from diagrams.azure.devops import ApplicationInsights
from diagrams.azure.general import ServerFarm
from diagrams.onprem.client import Users

# Graph Attributes
graph_attr = {
    "splines": "ortho",
    "nodesep": "0.8",
    "ranksep": "1.2",
    "fontsize": "14",
    "bgcolor": "white",
    "pad": "0.5"
}

# Cluster Attributes
frontend_cluster_attr = {"fontsize": "13", "bgcolor": "#E3F2FD", "style": "rounded", "margin": "15"}
backend_cluster_attr = {"fontsize": "13", "bgcolor": "#F3E5F5", "style": "rounded", "margin": "15"}
data_cluster_attr = {"fontsize": "13", "bgcolor": "#FFF3E0", "style": "rounded", "margin": "15"}

with Diagram("Contoso Architecture", show=False, direction="TB", graph_attr=graph_attr, filename="diagrams/contoso_architecture", outformat=["png", "dot"]):
    users = Users("Users")
    
    with Cluster("VNet: vnet-contoso-auea-001 (10.10.0.0/16)"):
        
        # Shared Resources in VNet
        fw = Firewall("azfw-contoso")
        
        with Cluster("snet-frontend (10.10.1.0/24)", graph_attr=frontend_cluster_attr):
            agw = ApplicationGateway("agw-contoso")
            nsg_fe = NetworkSecurityGroupsClassic("NSG")
            rt_fe = RouteTables("Route Table")
            
        with Cluster("snet-backend (10.10.2.0/24)", graph_attr=backend_cluster_attr):
            web_app = AppServices("app-frontend-portal")
            asp_prod = ServerFarm("asp-contoso-prod")
            
            api_app = AppServices("app-order-api")
            asp_backend = ServerFarm("asp-contoso-backend")
            
            func_app = FunctionApps("func-order-processor")
            sb = ServiceBus("sb-contoso-orders")
            
            nsg_be = NetworkSecurityGroupsClassic("NSG")
            rt_be = RouteTables("Route Table")

        with Cluster("snet-data (10.10.3.0/24)", graph_attr=data_cluster_attr):
            sql_srv = SQLServers("sqlsrv-contoso")
            sql_db = SQLDatabases("sqldb-orders")
            st = StorageAccounts("stcontosodata001")
            kv = KeyVaults("kv-contoso-prod")
            
            pe_sql = PrivateEndpoint("PE-SQL")
            pe_st = PrivateEndpoint("PE-Storage")
            pe_kv = PrivateEndpoint("PE-KV")
            
            nsg_data = NetworkSecurityGroupsClassic("NSG")
            rt_data = RouteTables("Route Table")

    # Global/External
    afd = FrontDoors("afd-contoso")
    
    # Monitoring
    law = LogAnalyticsWorkspaces("law-contoso-prod")
    appi = ApplicationInsights("appi-contoso")

    # Connections
    users >> afd >> agw >> web_app
    web_app >> api_app
    api_app >> pe_sql >> sql_db
    api_app >> pe_st >> st
    
    func_app >> sb >> sql_db
    
    # Key Vault access
    web_app >> pe_kv >> kv
    api_app >> pe_kv
    func_app >> pe_kv
    
    # Monitoring
    web_app >> law
    api_app >> law
    func_app >> law
    sql_db >> law
    st >> law
    kv >> law
    agw >> law
    fw >> law
    
    web_app >> appi
    api_app >> appi
    func_app >> appi
    
    # Firewall
    nsg_fe >> fw
    nsg_be >> fw
    nsg_data >> fw
