import sand3d as s3d

OUTER_RADIUS = 40.0
HUB_RADIUS = 15.0
HUB_HEIGHT = 5.0
BLADE_ROOT_RADIUS = HUB_RADIUS - 1.0
BLADE_TIP_RADIUS = OUTER_RADIUS
BLADE_THICKNESS = 4.0
BLADE_WIDTH = 6.0
BORE_DIAMETER = 6.0
CHAMFER_DIST = 1.0
SOCKET_WIDTH = 8.0
SOCKET_DEPTH = 4.0
NUM_BLADES = 12

def blade():
    return s3d.extrude("blade", s3d.poly([(BLADE_ROOT_RADIUS, -BLADE_WIDTH / 2), (BLADE_ROOT_RADIUS, BLADE_WIDTH / 2), (BLADE_TIP_RADIUS, 0)]), 2 * BLADE_THICKNESS, both=True)

hub = s3d.at(s3d.cylinder("TurbineWheel", 2 * HUB_RADIUS, HUB_HEIGHT), z=4)
s3d.chamfer(hub, CHAMFER_DIST, edges="top bottom", angle=30)
blades = s3d.at(blade(), on=s3d.ring(NUM_BLADES, 0), z=4)
s3d.join(hub, blades)
socket = s3d.at(s3d.box("socket", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_DEPTH + CHAMFER_DIST), x=HUB_RADIUS / 2, z=0)
s3d.cut(hub, socket)
s3d.hole(hub, BORE_DIAMETER)