import sand3d as s3d

OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
WALL_THICKNESS = 2.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_RADIUS = (OUTER_DIAMETER / 2) - WALL_THICKNESS - 5.0
OUTER_FILLET = 1.0

base = s3d.cylinder("Flange", OUTER_DIAMETER, FLANGE_THICKNESS)
s3d.fillet(base, OUTER_FILLET, edges="top")
cavity_radius = (OUTER_DIAMETER / 2) - WALL_THICKNESS
cavity_depth = FLANGE_THICKNESS - 2 * WALL_THICKNESS
cavity = s3d.cylinder("Internal cavity", cavity_radius * 2, cavity_depth)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(base, cavity)
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=s3d.ring(4, MOUNTING_HOLE_RADIUS))