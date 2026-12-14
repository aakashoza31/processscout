import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 50.0
BASE_HEIGHT = 8.0
BASE_CHAMFER = 0.8
CAVITY_DIAMETER = 30.0
CAVITY_DEPTH = 20.0
RADIUS = 80.0
CONNECTOR_HEIGHT = 4.0

connector = s3d.at(s3d.box("connector", 2 * RADIUS, 2 * RADIUS, CONNECTOR_HEIGHT), z=-CONNECTOR_HEIGHT)

def socket(x, y):
    ob = s3d.extrude("socket", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
    s3d.chamfer(ob, BASE_CHAMFER, edges="top")
    return s3d.at(ob, x=x, y=y, z=-BASE_HEIGHT)

s3d.join(connector,
    socket(RADIUS, 0),
    socket(RADIUS / 2, RADIUS * 0.866),
    socket(-RADIUS / 2, RADIUS * 0.866),
    socket(-RADIUS, 0),
    socket(-RADIUS / 2, -RADIUS * 0.866),
    socket(RADIUS / 2, -RADIUS * 0.866))