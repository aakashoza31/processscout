import sand3d as s3d
import math
JAW_LENGTH = 80.0
JAW_THICKNESS = 12.0
JAW_WIDTH = 30.0
FLANGE_DIAMETER = 60.0
FLANGE_THICKNESS = 8.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 5.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 2.0
INNER_RADIUS = JAW_THICKNESS / 2.0
OUTER_RADIUS = JAW_WIDTH / 2.0
jaw_top_start = JAW_LENGTH - FLANGE_THICKNESS
jaw_transition = OUTER_RADIUS - INNER_RADIUS
jaw = s3d.revolve("jaw", [(0, 0), (INNER_RADIUS, 0), (INNER_RADIUS, jaw_top_start), s3d.spline([(INNER_RADIUS, jaw_top_start), (OUTER_RADIUS, JAW_LENGTH)], tangents=((0, 1), (0, 1))), (0, JAW_LENGTH)])
flange = s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
rib = s3d.at(s3d.cylinder("rib", 2 * (INNER_RADIUS - RIB_THICKNESS), RIB_HEIGHT), y=FLANGE_THICKNESS)
s3d.join(flange, jaw, rib)
s3d.chamfer(flange, CHAMFER_SIZE, angle=30)
