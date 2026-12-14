import sand3d as s3d

BRACKET_WIDTH = 70
BRACKET_HEIGHT = 30
BRACKET_THICKNESS = 8
CUTOUT_RADIUS = 10
SCREW_HOLE_DIA = 3
SCREW_HEAD_DIA = 6
SCREW_HOLE_DEPTH = 5
FILLET_RADIUS = 2
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_OFFSET = 8
RIB_WIDTH = 6
RIB_THICK = 3
RIB_HEIGHT = 12
RIB_OFFSET = 8
SLOT_WIDTH = 5
SLOT_HEIGHT = 12
CSK_ANGLE = 5

plate = s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT), BRACKET_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="bottom")
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, BRACKET_WIDTH - 2 * MOUNT_HOLE_OFFSET, BRACKET_HEIGHT - 2 * MOUNT_HOLE_OFFSET))
slot = s3d.box("slot", SLOT_WIDTH, BRACKET_THICKNESS / 2, SLOT_HEIGHT)
slot = s3d.at(slot, y=BRACKET_HEIGHT / 2 - BRACKET_THICKNESS / 4, z=BRACKET_THICKNESS / 2)
s3d.cut(plate, slot)
s3d.hole(plate, SCREW_HOLE_DIA, on=s3d.Frame((0, BRACKET_HEIGHT / 2, BRACKET_THICKNESS / 2), normal=(0, 1, 0)), depth=BRACKET_HEIGHT)
s3d.hole(plate, SCREW_HOLE_DIA, on=s3d.Frame((0, BRACKET_HEIGHT / 2, BRACKET_THICKNESS / 2), normal=(0, 1, 0)), csk=(SCREW_HEAD_DIA, CSK_ANGLE))
left_rib = s3d.box("rib", RIB_WIDTH, RIB_THICK, RIB_HEIGHT)
left_rib = s3d.at(left_rib, x=-BRACKET_WIDTH / 2 + RIB_OFFSET, z=BRACKET_THICKNESS)
right_rib = s3d.at(s3d.copy(left_rib), x=BRACKET_WIDTH / 2 - RIB_OFFSET)
s3d.join(plate, left_rib, right_rib)