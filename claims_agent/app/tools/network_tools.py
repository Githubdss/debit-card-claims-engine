from app.services.network_router import route_to_network

def network_route_tool():
    def _route(claim: dict):
        return route_to_network(claim)
    return _route