import sand3d as s3d

SPACER_WIDTH = 80.0
SPACER_LENGTH = 50.0
SPACER_THICKNESS = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SETBACK = 2.0
RIB_SPACING = 10.0
CLEARANCE_HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 0.5

plate = s3d.box("Spacer", SPACER_WIDTH, SPACER_LENGTH, SPACER_THICKNESS)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
top_ribs = s3d.at(s3d.copy(rib), on=s3d.grid(8, 1, RIB_SPACING).move(y=-SPACER_LENGTH / 2 + RIB_SETBACK + RIB_WIDTH / 2 - 1), z=SPACER_THICKNESS)
bottom_ribs = s3d.at(s3d.copy(rib), on=s3d.grid(8, 1, RIB_SPACING).move(y=SPACER_LENGTH / 2 - RIB_SETBACK - RIB_WIDTH / 2 - 1), z=SPACER_THICKNESS)
left_ribs = s3d.at(s3d.copy(rib), on=s3d.grid(1, 5, 0, RIB_SPACING).move(x=-SPACER_WIDTH / 2 + RIB_SETBACK + RIB_WIDTH / 2, y=-1), z=SPACER_THICKNESS)
right_ribs = s3d.at(rib, on=s3d.grid(1, 5, 0, RIB_SPACING).move(x=SPACER_WIDTH / 2 - RIB_SETBACK - RIB_WIDTH / 2, y=-1), z=SPACER_THICKNESS)
s3d.join(plate, top_ribs, bottom_ribs, left_ribs, right_ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")