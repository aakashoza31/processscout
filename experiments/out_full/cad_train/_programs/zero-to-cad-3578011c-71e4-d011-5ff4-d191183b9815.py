import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 3.0
CLAMP_LENGTH = 70.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 2.0
NUMBER_OF_RIBS = 4
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0
CHAMFER_DISTANCE = 0.5

shell = s3d.cylinder("Clamp", 2 * OUTER_RADIUS, CLAMP_LENGTH)
cavity = s3d.cylinder("cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), CLAMP_LENGTH - 2 * WALL_THICKNESS)
shell = s3d.cut(shell, s3d.at(cavity, z=WALL_THICKNESS))
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
rib = s3d.chamfer(rib, CHAMFER_DISTANCE, edges="side")
ribs = s3d.at(rib, on=s3d.ring(NUMBER_OF_RIBS, OUTER_RADIUS - WALL_THICKNESS))
shell = s3d.join(shell, ribs)
s3d.hole(shell, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))