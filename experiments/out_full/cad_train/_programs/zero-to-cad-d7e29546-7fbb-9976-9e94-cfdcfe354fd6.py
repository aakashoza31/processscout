import sand3d as s3d

HOUSING_LENGTH = 70.0
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 4.0
FLANGE_EXTENSION = 6.0
FLANGE_THICKNESS = 8.0
HELIX_PITCH = 10.0
HELIX_TURNS = 3
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 1.5
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 3.0
HOLE_COUNT = 6
HOLE_Z = HOUSING_LENGTH / 2.0

outer_radius = OUTER_DIAMETER / 2.0
inner_radius = outer_radius - WALL_THICKNESS
flange_outer_radius = outer_radius + FLANGE_EXTENSION
helix_height = HELIX_PITCH * HELIX_TURNS

housing = s3d.cylinder("housing", OUTER_DIAMETER, HOUSING_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, HOUSING_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
flange = s3d.at(s3d.cylinder("flange", flange_outer_radius * 2, FLANGE_THICKNESS), z=HOUSING_LENGTH)
s3d.join(housing, flange)

groove_path = s3d.helix(inner_radius * 2 - GROOVE_DEPTH, HELIX_PITCH, helix_height)
groove_tool = s3d.sweep("helical groove cutter", s3d.rect(GROOVE_WIDTH, GROOVE_DEPTH), groove_path)
s3d.cut(housing, groove_tool)

hole_tool = s3d.cylinder("radial hole cutter", HOLE_DIAMETER, HOLE_DEPTH + WALL_THICKNESS)
hole_frames = s3d.ring(HOLE_COUNT, outer_radius - HOLE_DEPTH / 2).move(z=HOLE_Z)
holes = s3d.at(hole_tool, rx=90, on=hole_frames)
s3d.cut(housing, holes)