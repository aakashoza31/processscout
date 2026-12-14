import sand3d as s3d
import math

ACROSS_FLATS = 80.0
OUTER_RADIUS = ACROSS_FLATS / math.sqrt(3)
BASE_THICKNESS = 5.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 2.0
HOLE_GRID_RADIUS = 25.0

base = s3d.at(s3d.extrude("base", s3d.polygon(6, 2 * OUTER_RADIUS), BASE_THICKNESS), rz=30)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(12, HOLE_GRID_RADIUS))
s3d.chamfer(base, FILLET_RADIUS, edges="all", angle=25)