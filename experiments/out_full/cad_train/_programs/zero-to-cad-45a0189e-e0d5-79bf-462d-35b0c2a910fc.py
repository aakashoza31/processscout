import sand3d as s3d
import math
OUTER_SIDE = 20.0
WALL_THICKNESS = 1.0
REVOLVE_RADIUS = 30.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 5
HOLE_ANGLE_STEP = 360.0 / HOLE_COUNT
CYLINDER_HEIGHT = OUTER_SIDE
OUTER_RADIUS = REVOLVE_RADIUS + OUTER_SIDE / 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
INNER_HEIGHT = CYLINDER_HEIGHT - 2.0 * WALL_THICKNESS
HOLE_OFFSET = OUTER_RADIUS - WALL_THICKNESS / 2.0
HOLE_CUTTER_LENGTH = CYLINDER_HEIGHT * 2.0
result = s3d.cylinder("Shell", OUTER_RADIUS * 2.0, CYLINDER_HEIGHT)
s3d.fillet(result, FILLET_RADIUS, edges="all")
cavity = s3d.cylinder("Cavity", INNER_RADIUS * 2.0, INNER_HEIGHT)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.fillet(cavity, FILLET_RADIUS, edges="all")
s3d.cut(result, cavity)
cutter = s3d.cylinder("Radial hole cutter", HOLE_DIAMETER, HOLE_CUTTER_LENGTH)
s3d.at(cutter, ry=90, z=CYLINDER_HEIGHT / 2.0)
cutters = s3d.at(cutter, on=s3d.ring(HOLE_COUNT, HOLE_OFFSET))
s3d.cut(result, cutters)