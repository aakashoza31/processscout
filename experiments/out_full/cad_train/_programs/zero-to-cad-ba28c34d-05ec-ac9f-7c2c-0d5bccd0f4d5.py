import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 50
LENGTH = 70
WALL_THICKNESS = 12
CHAMFER_DISTANCE = 2
SPLINE_COUNT = 6
SPLINE_WIDTH = 5
SPLINE_DEPTH = 4

outer = s3d.cylinder("ShaftSleeve", OUTER_DIAMETER, LENGTH)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="top bottom", angle=30)
cavity = s3d.at(s3d.cylinder("Sleeve cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
splines = s3d.at(s3d.cylinder("Spline cut", SPLINE_WIDTH, LENGTH), on=s3d.ring(SPLINE_COUNT, INNER_DIAMETER / 2 - SPLINE_DEPTH / 2))
s3d.cut(outer, splines)