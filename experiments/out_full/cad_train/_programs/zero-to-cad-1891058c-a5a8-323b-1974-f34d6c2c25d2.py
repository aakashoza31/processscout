import sand3d as s3d

IMPELLER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
HUB_DEPTH = 10.0
BASE_THICKNESS = 5.0
VANE_WIDTH = 8.0
VANE_HEIGHT = 3.0
RIM_CHAMFER = 2.0
HUB_CHAMFER = 1.0
SHAFT_RADIUS = 5.0
VANE_LENGTH = (IMPELLER_DIAMETER - HUB_DIAMETER) / 2.0 - RIM_CHAMFER

base = s3d.cylinder("Impeller", IMPELLER_DIAMETER, BASE_THICKNESS)
s3d.hole(base, HUB_DIAMETER, depth=BASE_THICKNESS)
s3d.chamfer(base, RIM_CHAMFER, edges="top bottom")
vanes = s3d.extrude("Vane", s3d.rect(VANE_LENGTH, VANE_WIDTH), VANE_HEIGHT)
vanes = s3d.at(vanes, z=BASE_THICKNESS, on=s3d.ring(4, HUB_DIAMETER / 2.0 + VANE_LENGTH / 2.0))
s3d.join(base, vanes)