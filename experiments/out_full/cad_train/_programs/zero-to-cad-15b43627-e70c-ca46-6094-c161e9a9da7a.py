import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 60.0
WALL_THICKNESS = 5.0
RECESS_DIAMETER = 30.0
RECESS_DEPTH = 20.0
FILLET_RADIUS = 2.0
MOUNTING_HOLE_DIA = 4.0

part = s3d.cylinder("CylindricalShellPart", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("Internal cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, cavity)
s3d.hole(part, RECESS_DIAMETER, depth=RECESS_DEPTH + WALL_THICKNESS)
s3d.hole(part, MOUNTING_HOLE_DIA, on=[(OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, 0), (-(OUTER_DIAMETER / 2 - WALL_THICKNESS / 2), 0)])
s3d.fillet(part, FILLET_RADIUS, edges="all")