import sand3d as s3d
import math

OUTER_DIAMETER = 60.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
LIP_THICKNESS = 2.0
LIP_HEIGHT = 4.0
KNURL_PITCH = 6.0
KNURL_DEPTH = 0.8
KNURL_WIDTH = 2.0
KNURL_HEIGHT = WALL_THICKNESS
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5.0
HOLE_CENTER_RADIUS = OUTER_DIAMETER / 2.0 - WALL_THICKNESS - 5.0
HOLE_COUNT = 4
SEAL_GROOVE_WIDTH = 2.0
SEAL_GROOVE_DEPTH = 0.8
SEAL_GROOVE_HEIGHT = 2.0

body = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove_outer_radius = OUTER_DIAMETER / 2.0 - WALL_THICKNESS - SEAL_GROOVE_WIDTH / 2.0
groove_inner_radius = groove_outer_radius - SEAL_GROOVE_DEPTH
groove = s3d.at(s3d.tube("Seal groove", 2 * groove_outer_radius, 2 * groove_inner_radius, SEAL_GROOVE_HEIGHT), z=CAP_HEIGHT - LIP_HEIGHT - SEAL_GROOVE_HEIGHT)
s3d.cut(body, groove)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CENTER_RADIUS))
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)