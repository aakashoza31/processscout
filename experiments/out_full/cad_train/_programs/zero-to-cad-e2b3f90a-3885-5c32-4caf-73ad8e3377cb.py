import sand3d as s3d
FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_THICKNESS = 10.0
WALL_THICKNESS = 5.0
SLOT_WIDTH = 15.0
SLOT_HEIGHT = 20.0
HOLE_DIAMETER = 6.0
HOLE_EDGE_OFFSET = 10.0
CHAMFER_DISTANCE = 1.0
CUTTER_DEPTH = FRAME_THICKNESS + 1.0

frame = s3d.extrude("frame", s3d.rect(FRAME_WIDTH, FRAME_HEIGHT), FRAME_THICKNESS)
inner = s3d.at(s3d.extrude("inner cutter", s3d.rect(FRAME_WIDTH - 2.0 * WALL_THICKNESS, FRAME_HEIGHT - 2.0 * WALL_THICKNESS), CUTTER_DEPTH), z=-0.5)
s3d.cut(frame, inner)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), CUTTER_DEPTH), x=FRAME_WIDTH / 2.0, z=-0.5)
s3d.cut(frame, slot)
s3d.chamfer(frame, CHAMFER_DISTANCE)