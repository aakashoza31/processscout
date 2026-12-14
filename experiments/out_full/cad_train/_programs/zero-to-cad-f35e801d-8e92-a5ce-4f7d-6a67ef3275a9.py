import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 80.0
FLANGE_THICKNESS = 10.0
FLANGE_CORNER_RADIUS = 5.0
CUTOUT_WIDTH = 30.0
CUTOUT_HEIGHT = 20.0
HOLE_CLEARANCE_DIA = 9.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0
CHAMFER_DIST = 1.0

plate = s3d.at(s3d.extrude("flanged plate", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT), FLANGE_THICKNESS), z=FLANGE_THICKNESS / 2)
opening = s3d.at(s3d.extrude("opening cutter", s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), FLANGE_THICKNESS), z=FLANGE_THICKNESS / 2)
s3d.cut(plate, opening)
s3d.fillet(plate, FLANGE_CORNER_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_DIST, edges="side")
s3d.hole(plate, HOLE_CLEARANCE_DIA, on=s3d.grid(2, 2, FLANGE_WIDTH - 2 * HOLE_OFFSET_X, FLANGE_HEIGHT - 2 * HOLE_OFFSET_Y))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, FLANGE_HEIGHT, RIB_HEIGHT), on=s3d.grid(int(FLANGE_WIDTH / RIB_SPACING) + 1, 1, RIB_SPACING))
s3d.join(plate, ribs)