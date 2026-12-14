import sand3d as s3d

COIN_RADIUS = 20.0
COIN_THICKNESS = 3.0
EDGE_ROUND = 1.0
RELIEF_RADIUS = 15.2
RELIEF_HEIGHT = 1.0

coin = s3d.cylinder("Coin", COIN_RADIUS * 2, COIN_THICKNESS)
s3d.fillet(coin, EDGE_ROUND, edges="all")
relief = s3d.at(s3d.cylinder("Raised face", RELIEF_RADIUS * 2, RELIEF_HEIGHT), z=COIN_THICKNESS)
