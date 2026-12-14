import sand3d as s3d

KNOB_WIDTH = 80
KNOB_HEIGHT = 20
KNOB_DEPTH = 12
WALL_THICKNESS = 1.2
POCKET_WIDTH = 30
POCKET_HEIGHT = 10
POCKET_OFFSET_Y = -4
POCKET_DEPTH = 6
SLOT_WIDTH = 5
SLOT_LENGTH = KNOB_WIDTH - 2 * WALL_THICKNESS
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 2.0
SCREW_HOLE_DIAMETER = 3.5
SCREW_HOLE_OFFSET_X = 15
SCREW_HOLE_OFFSET_Y = 0

body = s3d.extrude("Knob", s3d.rect(KNOB_WIDTH, KNOB_HEIGHT, r=FILLET_RADIUS), KNOB_DEPTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=45)
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=KNOB_DEPTH, on=body.face("top"))
pocket_center_x = KNOB_WIDTH / 2 - POCKET_WIDTH / 2 - WALL_THICKNESS
pocket_frame = body.face("top").move(x=pocket_center_x, y=POCKET_OFFSET_Y)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=KNOB_DEPTH, on=pocket_frame)
hole_frame = body.face("top").move(x=-KNOB_WIDTH / 2 + SCREW_HOLE_OFFSET_X, y=SCREW_HOLE_OFFSET_Y)
s3d.hole(body, SCREW_HOLE_DIAMETER, depth=KNOB_DEPTH, on=hole_frame)