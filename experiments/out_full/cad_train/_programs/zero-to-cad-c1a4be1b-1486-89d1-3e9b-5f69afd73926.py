import sand3d as s3d

PLATE_WIDTH = 80
PLATE_LENGTH = 80
PLATE_THICKNESS = 8
BOSS_DIAMETER = 30
BOSS_HEIGHT = 12
EDGE_CHAMFER = 1
SLOT_LENGTH = 20
SLOT_WIDTH = 5
SLOT_SPACING = 25
EDGE_MARGIN = 10
HOLE_DIAMETER = 8
HOLE_OFFSET = 12
RIB_WIDTH = 10
RIB_HEIGHT = 3
RIB_OFFSET = 5

plate = s3d.extrude("base", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
s3d.join(plate, s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS))
slot_depth = PLATE_THICKNESS + BOSS_HEIGHT + 1
slot_top = s3d.extrude("slot_top", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), slot_depth)
top_frames = s3d.grid(3, 1, SLOT_SPACING).move(x=-SLOT_SPACING / 2, y=PLATE_LENGTH / 2 - EDGE_MARGIN - SLOT_WIDTH / 2)
bottom_frames = s3d.grid(3, 1, SLOT_SPACING).move(x=-SLOT_SPACING / 2, y=-PLATE_LENGTH / 2 + EDGE_MARGIN + SLOT_WIDTH / 2)
s3d.cut(plate, s3d.at(slot_top, on=top_frames), s3d.at(s3d.extrude("slot_bottom", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), slot_depth), on=bottom_frames))
slot_side = s3d.extrude("slot_side", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), slot_depth)
right_frames = s3d.grid(3, 1, SLOT_SPACING).move(x=PLATE_WIDTH / 2 - EDGE_MARGIN - SLOT_WIDTH / 2, y=-SLOT_SPACING / 2).turn(rz=90)
left_frames = s3d.grid(3, 1, SLOT_SPACING).move(x=-PLATE_WIDTH / 2 + EDGE_MARGIN + SLOT_WIDTH / 2, y=-SLOT_SPACING / 2).turn(rz=90)
s3d.cut(plate, s3d.at(slot_side, on=right_frames), s3d.at(s3d.extrude("slot_left", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), slot_depth), on=left_frames))
s3d.hole(plate, HOLE_DIAMETER, on=[(PLATE_WIDTH / 2 - HOLE_OFFSET, PLATE_LENGTH / 2 - HOLE_OFFSET), (-PLATE_WIDTH / 2 + HOLE_OFFSET, PLATE_LENGTH / 2 - HOLE_OFFSET), (PLATE_WIDTH / 2 - HOLE_OFFSET, -PLATE_LENGTH / 2 + HOLE_OFFSET), (-PLATE_WIDTH / 2 + HOLE_OFFSET, -PLATE_LENGTH / 2 + HOLE_OFFSET)])
rib_length = PLATE_LENGTH - 2 * RIB_OFFSET
rib_x = PLATE_WIDTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT)
s3d.join(plate, s3d.at(rib, x=rib_x), s3d.at(s3d.copy(rib), x=-rib_x))