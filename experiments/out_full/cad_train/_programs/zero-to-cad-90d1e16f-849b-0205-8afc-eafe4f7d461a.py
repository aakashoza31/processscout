import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
FRAME_THICKNESS = 5.0
FRAME_WALL = 5.0
BOSS_DIAMETER = 15.0
BOSS_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 3.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 3.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 2.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 0.0

inner_width = OUTER_WIDTH - 2 * FRAME_WALL
inner_height = OUTER_HEIGHT - 2 * FRAME_WALL
slot_y = -OUTER_HEIGHT / 2 + FRAME_WALL / 2
rib_y = OUTER_HEIGHT / 2 - FRAME_WALL / 2

frame = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), FRAME_THICKNESS)
opening = s3d.at(s3d.extrude("Opening cutter", s3d.rect(inner_width, inner_height), FRAME_THICKNESS + 2 * CHAMFER_DISTANCE), z=-CHAMFER_DISTANCE)
s3d.cut(frame, opening)
slot_cutter_depth = SLOT_DEPTH + CHAMFER_DISTANCE
slot_cutter = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, slot_cutter_depth), y=slot_y, z=FRAME_THICKNESS - SLOT_DEPTH)
s3d.cut(frame, slot_cutter)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=rib_y, z=FRAME_THICKNESS)
s3d.join(frame, rib)
s3d.chamfer(frame, CHAMFER_DISTANCE, angle=1)