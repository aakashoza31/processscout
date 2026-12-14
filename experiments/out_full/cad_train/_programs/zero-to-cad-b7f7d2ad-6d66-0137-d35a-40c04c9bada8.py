import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 3.0
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 20.0
FRAME_HEIGHT = 8.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 12.0
M3_HOLE_DIAMETER = 3.0
M3_CSK_DIAMETER = 5.5
M3_CSK_ANGLE = 82.0
GRID_SPACING = 12.0
BASE_CORNER_FILLET = 2.0

base = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_CORNER_FILLET), BASE_THICKNESS)
s3d.at(base, z=RIB_HEIGHT)
ribs = s3d.at(s3d.box("Underside rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(2, 2, BASE_LENGTH / 2, BASE_WIDTH / 2))
s3d.join(base, ribs)
frame = s3d.extrude("Frame", s3d.circle(FRAME_OUTER_RADIUS * 2), FRAME_HEIGHT)
s3d.hole(frame, FRAME_INNER_RADIUS * 2)
s3d.at(frame, z=BASE_THICKNESS + RIB_HEIGHT)
s3d.join(base, frame)
slot = s3d.box("Frame slot", SLOT_WIDTH, SLOT_HEIGHT, FRAME_HEIGHT + BASE_THICKNESS + FRAME_HEIGHT + RIB_HEIGHT)
s3d.at(slot, y=-FRAME_OUTER_RADIUS / 2)
s3d.cut(base, slot)
s3d.hole(base, M3_HOLE_DIAMETER, on=s3d.grid(3, 3, GRID_SPACING, GRID_SPACING))
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=30)
