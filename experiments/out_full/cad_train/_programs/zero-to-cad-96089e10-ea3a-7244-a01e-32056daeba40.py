import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 20.0
LEVER_THICKNESS = 10.0
FLANGE_LENGTH = 30.0
FLANGE_BASE_WIDTH = LEVER_WIDTH
FLANGE_TOP_WIDTH = 10.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 25.0
CHAMFER_DIST = 1.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 15.0

body = s3d.box("Lever", LEVER_WIDTH, LEVER_LENGTH, LEVER_THICKNESS)
s3d.hole(body, HOLE_DIAMETER, on=(0, -LEVER_LENGTH / 2 + HOLE_OFFSET))
s3d.chamfer(body, CHAMFER_DIST, edges="top bottom")
rib_count = int((LEVER_LENGTH - FLANGE_LENGTH) // RIB_SPACING)
rib_length = LEVER_WIDTH + (rib_count - 1) * RIB_SPACING
rib = s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT)
rib = s3d.at(rib, y=-LEVER_LENGTH / 2 + RIB_SPACING / 2 + (rib_count - 1) * RIB_SPACING / 2, z=LEVER_THICKNESS)
s3d.join(body, rib)
s3d.transform(body, y=LEVER_LENGTH / 2 - (LEVER_LENGTH + rib_length) / 2, z=0)