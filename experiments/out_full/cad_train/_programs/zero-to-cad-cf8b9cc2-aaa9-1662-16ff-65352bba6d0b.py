import sand3d as s3d

CASE_LENGTH = 80.0
CASE_WIDTH = 50.0
CASE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 1.5
HOLE_DIAMETER = 3.0
HOLE_OFFSET = 10.0
PCB_LENGTH = 60.0
PCB_WIDTH = 30.0
PCB_HEIGHT = 4.0
LID_THICKNESS = 2.0
SNAP_TAB_WIDTH = 4.0
SNAP_TAB_HEIGHT = 3.0
SNAP_TAB_SPACING = 12.0

body = s3d.box("case", CASE_LENGTH, CASE_WIDTH, CASE_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="side")
s3d.pocket(body, s3d.rect(CASE_LENGTH - 2 * WALL_THICKNESS, CASE_WIDTH - 2 * WALL_THICKNESS), depth=CASE_HEIGHT - WALL_THICKNESS, on=body.face("top"))
s3d.pocket(body, s3d.rect(PCB_LENGTH, PCB_WIDTH), depth=PCB_HEIGHT, on=body.face("bottom"))
s3d.hole(body, HOLE_DIAMETER, depth=CASE_LENGTH, on=s3d.grid(2, 2, CASE_WIDTH - 2 * HOLE_OFFSET, CASE_HEIGHT - 2 * HOLE_OFFSET).turn(ry=90).move(z=CASE_HEIGHT / 2))
lid = s3d.at(s3d.box("lid", CASE_LENGTH - 2 * WALL_THICKNESS, CASE_WIDTH - 2 * WALL_THICKNESS, LID_THICKNESS), z=CASE_HEIGHT - WALL_THICKNESS)
s3d.join(body, lid)
tab = s3d.at(s3d.box("snap tab", SNAP_TAB_WIDTH, SNAP_TAB_HEIGHT, LID_THICKNESS), z=CASE_HEIGHT - WALL_THICKNESS)
front = s3d.at(s3d.copy(tab), on=s3d.grid(3, 1, SNAP_TAB_SPACING).move(x=-(CASE_LENGTH / 2 - WALL_THICKNESS - 2 * SNAP_TAB_SPACING), y=CASE_WIDTH / 2 - WALL_THICKNESS + SNAP_TAB_HEIGHT / 2))
rear = s3d.at(s3d.copy(tab), on=s3d.grid(3, 1, SNAP_TAB_SPACING).move(x=-(CASE_LENGTH / 2 - WALL_THICKNESS - 2 * SNAP_TAB_SPACING), y=-(CASE_WIDTH / 2 - WALL_THICKNESS + SNAP_TAB_HEIGHT / 2)))
s3d.join(body, front)
s3d.join(body, rear)