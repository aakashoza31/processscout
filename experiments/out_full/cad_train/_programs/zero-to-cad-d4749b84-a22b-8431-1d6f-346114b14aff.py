import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
THICKNESS = 10.0
FLANGE_HEIGHT = 8.0
FLANGE_OUTER_RADIUS = 45.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 25.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 12.0
RIB_WIDTH = 4.0
RIB_HEIGHT = FLANGE_HEIGHT - 2 * FILLET_RADIUS

base = s3d.tube("base", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, THICKNESS)
slot = s3d.box("side slot", SLOT_WIDTH, SLOT_HEIGHT, THICKNESS + FLANGE_HEIGHT)
slot = s3d.at(slot, x=OUTER_RADIUS - SLOT_WIDTH / 2)
base = s3d.cut(base, slot)
flange = s3d.cylinder("raised flange", 2 * FLANGE_OUTER_RADIUS, FLANGE_HEIGHT)
flange = s3d.at(flange, z=THICKNESS)
flange = s3d.chamfer(flange, CHAMFER_DISTANCE, angle=30, edges="top")
base = s3d.join(base, flange)
base = s3d.hole(base, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=base.face("top"))
base = s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
ribs = s3d.box("rib", RIB_WIDTH, FLANGE_HEIGHT, RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.ring(4, (OUTER_RADIUS + FLANGE_OUTER_RADIUS) / 2), z=THICKNESS)
base = s3d.join(base, ribs)