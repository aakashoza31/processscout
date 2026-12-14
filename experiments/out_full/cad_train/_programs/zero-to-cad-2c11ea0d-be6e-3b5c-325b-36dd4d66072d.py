import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
CENTRAL_BOSS_DIAMETER = 30.0
CHAMFER_DISTANCE = 0.3
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_RADIUS = OUTER_DIAMETER / 2 - RIB_WIDTH / 2
SLOT_LENGTH = 40.0
SLOT_WIDTH = 5.0
NOTCH_WIDTH = 4.0
NOTCH_DEPTH = 2.0
NOTCH_SPACING_ANGLE = 45.0
TOTAL_HEIGHT = PLATE_THICKNESS + RIB_HEIGHT
CLEARANCE = PLATE_THICKNESS + RIB_HEIGHT

base = s3d.cylinder("base", OUTER_DIAMETER, PLATE_THICKNESS)
rib = s3d.at(s3d.tube("rib", OUTER_DIAMETER, OUTER_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)
boss = s3d.cylinder("boss", CENTRAL_BOSS_DIAMETER, TOTAL_HEIGHT)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
s3d.hole(base, INNER_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
slot_x = s3d.extrude("slot_x", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), TOTAL_HEIGHT + CLEARANCE)
slot_y = s3d.at(s3d.copy(slot_x), rz=90)
s3d.cut(base, s3d.at(slot_x, z=-CLEARANCE), s3d.at(slot_y, z=-CLEARANCE))
notches = s3d.extrude("notch", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), RIB_HEIGHT + CLEARANCE)
notches = s3d.at(notches, z=PLATE_THICKNESS)
s3d.cut(base, s3d.at(notches, on=s3d.ring(8, MOUNT_HOLE_RADIUS)))