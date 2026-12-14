import sand3d as s3d

PIPE_LENGTH = 100.0
OUTER_MAJOR = 40.0
OUTER_MINOR = 20.0
WALL_THICKNESS = 2.0
GROOVE_DEPTH = 1.0
GROOVE_WIDTH = 10.0
SCREW_HOLE_DIAMETER = 3.0
CHAMFER_SIZE = 0.5
HOLE_COUNT = 16

outer = s3d.extrude("OuterPipe", s3d.ellipse(OUTER_MAJOR, OUTER_MINOR), PIPE_LENGTH)
inner_depth = PIPE_LENGTH - 2 * WALL_THICKNESS
inner = s3d.at(s3d.extrude("InnerCavity", s3d.ellipse(OUTER_MAJOR - 2 * WALL_THICKNESS, OUTER_MINOR - 2 * WALL_THICKNESS), inner_depth), z=WALL_THICKNESS)
s3d.cut(outer, inner)

groove_outer = s3d.at(s3d.extrude("GrooveOuter", s3d.ellipse(OUTER_MAJOR + 2 * (GROOVE_DEPTH + WALL_THICKNESS / 2), OUTER_MINOR + 2 * (GROOVE_DEPTH + WALL_THICKNESS / 2)), GROOVE_WIDTH), z=(PIPE_LENGTH - GROOVE_WIDTH) / 2)
groove_inner = s3d.at(s3d.extrude("GrooveInner", s3d.ellipse(OUTER_MAJOR - 2 * GROOVE_DEPTH, OUTER_MINOR - 2 * GROOVE_DEPTH), GROOVE_WIDTH + 2 * WALL_THICKNESS), z=(PIPE_LENGTH - GROOVE_WIDTH) / 2 - WALL_THICKNESS)
s3d.cut(groove_outer, groove_inner)
s3d.cut(outer, groove_outer)

s3d.hole(outer, SCREW_HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, OUTER_MAJOR / 2 - WALL_THICKNESS / 2))
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)
