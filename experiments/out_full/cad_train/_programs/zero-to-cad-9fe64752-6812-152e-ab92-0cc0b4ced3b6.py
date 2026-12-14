import sand3d as s3d
LENGTH = 80.0
FLANGE_WIDTH = 40.0
FLANGE_THICKNESS = 5.0
WEB_HEIGHT_BOTTOM = 20.0
WEB_HEIGHT_TOP = 30.0
WALL_THICKNESS = 4.0
CHAMFER = 1.0
HOLE_DIA = 5.0
HOLE_SPACING = 20.0
HOLE_COUNT = 3
EDGE_CLEARANCE = 8.0
outer_bottom = s3d.at(s3d.rect(FLANGE_WIDTH, 2 * FLANGE_THICKNESS + WEB_HEIGHT_BOTTOM), z=0)
outer_top = s3d.at(s3d.rect(FLANGE_WIDTH, 2 * FLANGE_THICKNESS + WEB_HEIGHT_TOP), z=LENGTH)
body = s3d.loft("Channel", outer_bottom, outer_top)
hole_frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, 0, on=s3d.Frame((0, FLANGE_THICKNESS + WEB_HEIGHT_TOP/2, LENGTH/2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(body, HOLE_DIA, on=hole_frames, depth=FLANGE_THICKNESS + 2*CHAMFER)
s3d.chamfer(body, CHAMFER, angle=20)