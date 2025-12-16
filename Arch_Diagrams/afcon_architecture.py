from diagrams import Diagram, Cluster, Edge
from diagrams.onprem.client import Users, Client
from diagrams.onprem.network import Internet
from diagrams.onprem.database import Postgresql
from diagrams.onprem.vcs import Git
from diagrams.onprem.container import Docker
from diagrams.programming.framework import React
from diagrams.programming.language import Nodejs, Typescript
from diagrams.saas.cdn import Cloudflare
from diagrams.saas.communication import Twilio  # Using as placeholder for Email/SMS 2FA
from diagrams.azure.general import Usericon

# Graph Attributes
graph_attr = {
    "splines": "ortho",
    "nodesep": "0.8",
    "ranksep": "1.2",
    "fontsize": "14",
    "bgcolor": "white",
    "pad": "0.5",
    "compound": "true"
}

# Cluster Attributes
frontend_cluster_attr = {"fontsize": "13", "bgcolor": "#E3F2FD", "style": "rounded", "margin": "15"}
backend_cluster_attr = {"fontsize": "13", "bgcolor": "#F3E5F5", "style": "rounded", "margin": "15"}
data_cluster_attr = {"fontsize": "13", "bgcolor": "#FFF3E0", "style": "rounded", "margin": "15"}
security_cluster_attr = {"fontsize": "13", "bgcolor": "#FFEBEE", "style": "rounded", "margin": "15"}

with Diagram("AFCON 2025 Ticket Reservation System\nSecure 2FA Architecture", 
             filename="diagrams/afcon_architecture",
             outformat=["png", "dot"],
             show=False, 
             direction="TB", 
             graph_attr=graph_attr):

    user = Users("End Users\n(Fans)")
    
    with Cluster("DevOps & Source Control"):
        git = Git("GitHub Repository")

    with Cluster("Security Layer", graph_attr=security_cluster_attr):
        cf = Cloudflare("Cloudflare\n(WAF, DDoS, Bot Protection)")

    with Cluster("Application Layer (Dockerized)"):
        
        with Cluster("Frontend Container", graph_attr=frontend_cluster_attr):
            docker_fe = Docker("Docker")
            client_app = React("Next.js Client\n(Secure Cookies/HttpOnly)")
            docker_fe - client_app
        
        with Cluster("Backend Container", graph_attr=backend_cluster_attr):
            docker_be = Docker("Docker")
            api = Nodejs("NestJS API\n(Auth, Rate Limiting, 2FA Logic)")
            docker_be - api
            
    with Cluster("Data Persistence Layer", graph_attr=data_cluster_attr):
        db = Postgresql("PostgreSQL\n(User Data, Tickets, Transactions)")
        
    with Cluster("External Services"):
        email_service = Internet("Email Service\n(SMTP/SendGrid)")

    # Flows
    
    # User Access
    user >> Edge(label="HTTPS (TLS)") >> cf
    cf >> Edge(label="Filtered Traffic") >> client_app
    
    # Auth Flow
    client_app >> Edge(label="Login Credentials") >> api
    api >> Edge(label="Validate User") >> db
    
    # 2FA Flow
    api >> Edge(label="Generate 2FA Code") >> email_service
    email_service >> Edge(label="Send Code", style="dashed") >> user
    user >> Edge(label="Input 2FA Code", style="dashed") >> client_app
    client_app >> Edge(label="Verify Code") >> api
    
    # Session Management
    api >> Edge(label="Issue JWT (HttpOnly Cookie)") >> client_app
    
    # Data Flow
    api >> Edge(label="Prisma ORM\n(Read/Write)") >> db
    
    # DevOps
    git >> Edge(label="CI/CD Deployment", style="dotted") >> client_app
    git >> Edge(label="CI/CD Deployment", style="dotted") >> api

print("✓ PNG and DOT files generated in diagrams/")

import subprocess
try:
    subprocess.run([
        "graphviz2drawio", 
        "diagrams/afcon_architecture.dot", 
        "diagrams/afcon_architecture.drawio"
    ], check=True)
    print("✓ Draw.io file generated: diagrams/afcon_architecture.drawio")
except Exception as e:
    print(f"✗ Failed to convert to Draw.io format: {e}")
