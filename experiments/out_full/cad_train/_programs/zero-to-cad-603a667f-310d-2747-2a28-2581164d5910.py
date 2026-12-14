import sand3d as s3d

MODULE = 2.0
NUM_TEETH = 36
PITCH_DIAMETER = MODULE * NUM_TEETH
PITCH_RADIUS = PITCH_DIAMETER / 2
ADDENDUM = MODULE
DEDENDUM = 1.25 * MODULE
ROOT_RADIUS = PITCH_RADIUS - DEDENDUM
OUTER_RADIUS = PITCH_RADIUS + ADDENDUM
GEAR_THICKNESS = 10.0
BORE_RADIUS = 10.0
WALL_THICKNESS = 4.0
CHAMFER_SIZE = 0.5
KEYWAY_WIDTH = 4.0
RELIEF_DIAMETER = 8.0
RELIEF_DEPTH = GEAR_THICKNESS * 0.5

# Tooth endpoints alternate between the two sides of each radial tooth.
points = [ (OUTER_RADIUS, 0), (OUTER_RADIUS, OUTER_RADIUS * 0.0875), ]
gear = s3d.extrude("Gear", s3d.polygon(NUM_TEETH * 2, OUTER_RADIUS * 2), GEAR_THICKNESS)
cavity_radius = ROOT_RADIUS - WALL_THICKNESS
cavity_depth = GEAR_THICKNESS - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", cavity_radius * 2, cavity_depth), z=WALL_THICKNESS)
s3d.cut(gear, cavity)
s3d.hole(gear, BORE_RADIUS * 2)
keyway = s3d.at(s3d.box("keyway", KEYWAY_WIDTH, WALL_THICKNESS + 2, WALL_THICKNESS), x=BORE_RADIUS - WALL_THICKNESS / 2, z=GEAR_THICKNESS / 2 - WALL_THICKNESS / 2)
s3d.cut(gear, keyway)
relief_radius = (ROOT_RADIUS + OUTER_RADIUS) / 2
relief = s3d.at(s3d.cylinder("relief", RELIEF_DIAMETER, RELIEF_DEPTH), x=relief_radius, z=GEAR_THICKNESS - RELIEF_DEPTH)
s3d.cut(gear, relief)
s3d.chamfer(gear, CHAMFER_SIZE, angle=30)