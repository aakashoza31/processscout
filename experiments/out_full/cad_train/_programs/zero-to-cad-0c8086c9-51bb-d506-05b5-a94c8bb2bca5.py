import sand3d as s3d

SEGMENT_LENGTH = 80.0
LARGE_DIAMETER = 60.0
SMALL_DIAMETER = 30.0
WALL_THICKNESS = 4.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING = 20.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_HEIGHT = 12.0
VENT_SLOTS_CIRCUM = 6
VENT_SLOTS_ALONG = 4
VENT_SLOT_SPACING = SEGMENT_LENGTH / (VENT_SLOTS_ALONG + 1)
AVG_OUTER_RADIUS = (LARGE_DIAMETER + SMALL_DIAMETER) / 4
EXTRA_DEPTH = WALL_THICKNESS * 2

outer = s3d.cone("bellows", LARGE_DIAMETER, SEGMENT_LENGTH, d2=SMALL_DIAMETER)
inner = s3d.cone("inner", LARGE_DIAMETER - 2 * WALL_THICKNESS, SEGMENT_LENGTH, d2=SMALL_DIAMETER - 2 * WALL_THICKNESS)
bellows = s3d.cut(outer, inner)
s3d.chamfer(bellows, CHAMFER_DIST, angle=30)
s3d.hole(bellows, MOUNT_HOLE_DIA, on=[(-MOUNT_HOLE_SPACING / 2, 0), (MOUNT_HOLE_SPACING / 2, 0)])

def vent_row(body, z):
    cutter = s3d.box("vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, EXTRA_DEPTH)
    cutters = s3d.at(cutter, on=s3d.ring(VENT_SLOTS_CIRCUM, AVG_OUTER_RADIUS - WALL_THICKNESS / 2), z=z)
    return s3d.cut(body, cutters)

bellows = vent_row(bellows, VENT_SLOT_SPACING)
bellows = vent_row(bellows, 2 * VENT_SLOT_SPACING)
bellows = vent_row(bellows, 3 * VENT_SLOT_SPACING)