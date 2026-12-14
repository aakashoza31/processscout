import sand3d as s3d
import math

CONDUIT_LENGTH = 80.0
OUTER_FLAT_DISTANCE = 50.0
WALL_THICKNESS = 2.0
RIDGE_WIDTH = 6.0
RIDGE_HEIGHT = 3.0
HOLE_DIAMETER = 5.0
NUMBER_OF_HOLES = 5
CHAMFER_SIZE = 0.5
OUTER_RADIUS = OUTER_FLAT_DISTANCE / math.sqrt(3)
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS

part = s3d.extrude("outer conduit", s3d.polygon(6, OUTER_RADIUS * 2), CONDUIT_LENGTH)
inner = s3d.extrude("inner void", s3d.polygon(6, INNER_RADIUS * 2), CONDUIT_LENGTH)
part = s3d.cut(part, inner)
part = s3d.chamfer(part, CHAMFER_SIZE, edges="side")
ridge_center_x = INNER_RADIUS - RIDGE_HEIGHT / 2
ridge = s3d.at(s3d.extrude("internal ridge", s3d.rect(RIDGE_HEIGHT, RIDGE_WIDTH), CONDUIT_LENGTH), x=ridge_center_x)
part = s3d.join(part, ridge)
holes = s3d.cylinder("hole cutter", HOLE_DIAMETER, CONDUIT_LENGTH + WALL_THICKNESS + HOLE_DIAMETER)
part = s3d.cut(part, s3d.at(holes, on=s3d.ring(NUMBER_OF_HOLES, INNER_RADIUS)))