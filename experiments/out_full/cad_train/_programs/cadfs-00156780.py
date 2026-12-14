import sand3d as s3d

PLATE_HALF_WIDTH = 11.1
PLATE_HALF_STRAIGHT_LENGTH = 20.0
PLATE_THICKNESS = 5.0
MOUNT_HOLE_OFFSET = 15.0
MOUNT_HOLE_RADIUS = 2.125
CORE_RADIUS = 7.825
TOWER_RADIUS = 11.1
TOWER_HEIGHT = 19.5
TOP_RING_HEIGHT = 5.0
BORE_RADIUS = 4.75
TOP_FILLET_RADIUS = 2.5

plate = s3d.extrude("Capsule plate", s3d.slot(2 * PLATE_HALF_STRAIGHT_LENGTH, 2 * PLATE_HALF_WIDTH), PLATE_THICKNESS)
s3d.hole(plate, 2 * MOUNT_HOLE_RADIUS, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET))
core = s3d.at(s3d.cylinder("Central core", 2 * CORE_RADIUS, PLATE_THICKNESS), z=PLATE_THICKNESS)
s3d.join(plate, core)
tower = s3d.at(s3d.cylinder("Tower", 2 * TOWER_RADIUS, TOWER_HEIGHT + TOP_RING_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, tower)
s3d.hole(plate, 2 * BORE_RADIUS, depth=TOP_RING_HEIGHT, on=plate.face("top"))