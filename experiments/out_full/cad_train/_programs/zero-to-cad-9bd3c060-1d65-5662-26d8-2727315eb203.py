import sand3d as s3d
JAW_LENGTH = 80.0
JAW_HEIGHT = 40.0
BASE_THICKNESS = 10.0
STEP_WIDTH = 30.0
STEP_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 20.0
RIB_SPACING = 15.0
RIB_COUNT = 3
RIB_CUT_DEPTH = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 12.0
profile = [(-JAW_LENGTH / 2, -JAW_HEIGHT / 2), (JAW_LENGTH / 2, -JAW_HEIGHT / 2), (JAW_LENGTH / 2, JAW_HEIGHT / 2 - STEP_HEIGHT), (JAW_LENGTH / 2 - STEP_WIDTH, JAW_HEIGHT / 2 - STEP_HEIGHT), (JAW_LENGTH / 2 - STEP_WIDTH, JAW_HEIGHT / 2), (-JAW_LENGTH / 2, JAW_HEIGHT / 2)]
jaw = s3d.extrude("jaw", s3d.poly(profile), BASE_THICKNESS)
rib_tool = s3d.extrude("rib_cut", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_CUT_DEPTH)
rib_frames = [s3d.Frame((x, -JAW_HEIGHT / 2, BASE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)) for x in (-RIB_SPACING, 0, RIB_SPACING)]
s3d.cut(jaw, s3d.at(rib_tool, on=rib_frames))
s3d.chamfer(jaw, CHAMFER_DIST, edges="all", angle=30)