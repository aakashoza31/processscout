import sand3d as s3d
import math

OUTER_DIAMETER = 40.0
LENGTH = 60.0
WALL_THICKNESS = 4.0
TAPER_ANGLE_DEG = 6.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0
CLEARANCE = 0.5
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 8.0
POCKET_DEPTH = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
result = s3d.revolve("tube", [(outer_radius, 0), (outer_radius, LENGTH - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, LENGTH), (inner_radius + CHAMFER_DISTANCE, LENGTH), (inner_radius, LENGTH - CHAMFER_DISTANCE), (inner_radius, 0)])
groove = s3d.revolve("groove cutter", [(outer_radius, LENGTH / 2 - GROOVE_WIDTH / 2), (outer_radius, LENGTH / 2 + GROOVE_WIDTH / 2), (outer_radius - GROOVE_DEPTH, LENGTH / 2 + GROOVE_WIDTH / 2), (outer_radius - GROOVE_DEPTH, LENGTH / 2 - GROOVE_WIDTH / 2)])
s3d.cut(result, groove)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH), x=outer_radius - WALL_THICKNESS / 2 - POCKET_DEPTH / 2, z=LENGTH / 4)
s3d.cut(result, pocket)