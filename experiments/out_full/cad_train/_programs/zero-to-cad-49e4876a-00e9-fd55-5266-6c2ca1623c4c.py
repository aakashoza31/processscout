import sand3d as s3d
import math

CIRCLE_DIAMETER = 60
SQUARE_SIDE = 80
CAP_HEIGHT = 40
WALL_THICKNESS = 5
GROOVE_WIDTH = 8
GROOVE_DEPTH = 12
GROOVE_LENGTH = 30
CHAMFER_DIST = 2
MOUNT_HOLE_DIAMETER = 6
HOLE_SPACING = 40

outer = s3d.loft("outer", s3d.at(s3d.circle(CIRCLE_DIAMETER), z=0), s3d.at(s3d.rect(SQUARE_SIDE, SQUARE_SIDE), z=CAP_HEIGHT))
inner = s3d.loft("inner", s3d.at(s3d.circle(CIRCLE_DIAMETER - 2 * WALL_THICKNESS), z=0), s3d.at(s3d.rect(SQUARE_SIDE - 2 * WALL_THICKNESS, SQUARE_SIDE - 2 * WALL_THICKNESS), z=CAP_HEIGHT))
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DIST, edges="end", angle=30)
x_offset = SQUARE_SIDE / 2 - WALL_THICKNESS / 2 - GROOVE_WIDTH / 2
groove = s3d.at(s3d.box("groove", GROOVE_WIDTH, GROOVE_DEPTH, GROOVE_LENGTH), x=x_offset, y=0, z=(CAP_HEIGHT - GROOVE_LENGTH) / 2)
s3d.cut(outer, groove)