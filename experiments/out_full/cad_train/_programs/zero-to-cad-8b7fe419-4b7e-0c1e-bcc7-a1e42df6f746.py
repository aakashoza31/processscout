import sand3d as s3d
import math

LEG_HEIGHT = 70.0
WALL_THICKNESS = 8.0
STEP_HEIGHT = 20.0
STEP_DEPTH = 40.0
REVOLVE_ANGLE = 360
CENTRAL_HOLE_DIAMETER = 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 6.0
RIB_LENGTH = 12.0
RIB_CENTER_Z = 55.0
RIB_OVERLAP = 1.0
CHAMFER_SIZE = 1.0

upper_radius = WALL_THICKNESS + STEP_DEPTH
rib_center_radius = upper_radius - RIB_OVERLAP + RIB_LENGTH / 2
body = s3d.at(s3d.cylinder("LBracket", 2 * WALL_THICKNESS, STEP_HEIGHT), x=-RIB_LENGTH / 2 + RIB_OVERLAP / 2)
upper = s3d.at(s3d.cylinder("upper", 2 * upper_radius, LEG_HEIGHT - STEP_HEIGHT), x=-RIB_LENGTH / 2 + RIB_OVERLAP / 2, z=STEP_HEIGHT)
s3d.join(body, upper)
s3d.hole(body, CENTRAL_HOLE_DIAMETER, on=(-RIB_LENGTH / 2 + RIB_OVERLAP / 2, 0))
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), x=rib_center_radius - RIB_LENGTH / 2 + RIB_OVERLAP / 2, z=RIB_CENTER_Z - RIB_HEIGHT / 2)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)