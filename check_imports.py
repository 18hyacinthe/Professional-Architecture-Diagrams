from diagrams.azure import network, compute, database, storage, security, analytics, devops, integration, general

print("Network:", [x for x in dir(network) if not x.startswith('_')])
print("Compute:", [x for x in dir(compute) if not x.startswith('_')])
print("Database:", [x for x in dir(database) if not x.startswith('_')])
print("Storage:", [x for x in dir(storage) if not x.startswith('_')])
print("Security:", [x for x in dir(security) if not x.startswith('_')])
print("Analytics:", [x for x in dir(analytics) if not x.startswith('_')])
print("DevOps:", [x for x in dir(devops) if not x.startswith('_')])
print("Integration:", [x for x in dir(integration) if not x.startswith('_')])
print("General:", [x for x in dir(general) if not x.startswith('_')])
