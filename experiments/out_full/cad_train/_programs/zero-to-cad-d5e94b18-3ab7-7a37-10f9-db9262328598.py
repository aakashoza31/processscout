import sand3d as s3d

HUB_RADIUS = 20.0
HUB_HEIGHT = 10.0
FLANGE_RADIUS = 50.0
FLANGE_THICKNESS = 5.0
TOOTH_WIDTH = 4.0
TOOTH_DEPTH = 6.0
NUM_TEETH = 20
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_RADIUS = 30.0
MOUNT_HOLE_COUNT = 6
KEY_WIDTH = 4.0
KEY_DEPTH = 2.0
CHAMFER_SIZE = 0.5

carrier = s3d.at(s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=HUB_HEIGHT)
hub = s3d.cylinder("hub", 2 * HUB_RADIUS, HUB_HEIGHT)
s3d.join(carrier, hub)
pocket = s3d.extrude("tooth pocket", s3d.rect(TOOTH_WIDTH, TOOTH_DEPTH, chamfer=CHAMFER_SIZE), FLANGE_THICKNESS + CHAMFER_SIZE)
pockets = s3d.at(pocket, z=HUB_HEIGHT, on=s3d.ring(NUM_TEETH, FLANGE_RADIUS - TOOTH_DEPTH / 2))
s3d.cut(carrier, pockets)
s3d.hole(carrier, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS).offset(HUB_HEIGHT), depth=FLANGE_THICKNESS)
