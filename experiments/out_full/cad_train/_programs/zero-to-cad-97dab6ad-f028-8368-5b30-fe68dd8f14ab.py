import sand3d as s3d

FLANGE_OUTER_DIAMETER = 80
BASE_HEIGHT = 8
WALL_THICKNESS = 2
TAP_DIAMETER = 8.5
TAP_CHAMFER = 1.0
RIB_HEIGHT = 4
RIB_WIDTH = 6

outer_radius = FLANGE_OUTER_DIAMETER / 2
cavity_radius = outer_radius - WALL_THICKNESS
tap_radius = TAP_DIAMETER / 2
base = s3d.revolve("FlangeBase", [(tap_radius, 0), (outer_radius, 0), (outer_radius, BASE_HEIGHT - TAP_CHAMFER), (outer_radius - TAP_CHAMFER, BASE_HEIGHT), (tap_radius + TAP_CHAMFER, BASE_HEIGHT), (tap_radius, BASE_HEIGHT - TAP_CHAMFER)])
s3d.cut(base, s3d.at(s3d.cylinder("InternalCavity", cavity_radius * 2, BASE_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
rib = s3d.at(s3d.tube("PeripheralRib", FLANGE_OUTER_DIAMETER, FLANGE_OUTER_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT), z=BASE_HEIGHT)