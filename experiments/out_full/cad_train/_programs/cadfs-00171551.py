import sand3d as s3d

HALF_WIDTH = 259.3
HALF_HEIGHT = 188.0
CORNER_STEP = 33.0
THICKNESS = 2.0
HOLE_RADIUS = 3.25
SMALL_HOLE_RADIUS = 2.25
SLOT_RADIUS = 2.5
INNER_X = HALF_WIDTH - CORNER_STEP
INNER_Y = HALF_HEIGHT - CORNER_STEP
MOUNT_X = 236.6
SLOT_LEFT = 152.05
SLOT_RIGHT = 180.55
SLOT_BOTTOM = -125.5
SLOT_TOP = -104.5
ARC_LEFT_X = 123.4
ARC_RIGHT_X = 129.2
ARC_END_Y = -109.35
ARC_MID_X = 126.3
ARC_MID_Y = -121.35

plate = s3d.extrude("Plate", s3d.poly([(-INNER_X, -HALF_HEIGHT), (INNER_X, -HALF_HEIGHT), (INNER_X, -INNER_Y), (HALF_WIDTH, -INNER_Y), (HALF_WIDTH, INNER_Y), (INNER_X, INNER_Y), (INNER_X, HALF_HEIGHT), (-INNER_X, HALF_HEIGHT), (-INNER_X, INNER_Y), (-HALF_WIDTH, INNER_Y), (-HALF_WIDTH, -INNER_Y), (-INNER_X, -INNER_Y)]), THICKNESS)
mounts = s3d.grid(2, 4, 2 * MOUNT_X).move(y=18.25)
s3d.hole(plate, 2 * HOLE_RADIUS, on=mounts)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=[s3d.Frame((146.3, -115.0, 0)), s3d.Frame((186.3, -115.0, 0))])
slot_profile = s3d.rect(SLOT_RIGHT - SLOT_LEFT, SLOT_TOP - SLOT_BOTTOM, r=SLOT_RADIUS)
slot_tool = s3d.at(s3d.extrude("slot tool", slot_profile, 6), x=(SLOT_LEFT + SLOT_RIGHT) / 2, y=(SLOT_BOTTOM + SLOT_TOP) / 2, z=-2)
s3d.cut(plate, slot_tool)
opening = s3d.poly([(ARC_LEFT_X, ARC_END_Y), (ARC_MID_X, ARC_MID_Y), (ARC_RIGHT_X, ARC_END_Y)])
s3d.cut(plate, s3d.extrude("curved opening tool", opening, 6))