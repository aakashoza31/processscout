import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 12.0
FLANGE_THICKNESS = 10.0
WALL_THICKNESS = 2.0
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = 20.0
KEYWAY_OFFSET = 15.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 30.0
CHAMFER_SIZE = 1.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
shell_outer_radius = outer_radius - WALL_THICKNESS
shell_inner_radius = inner_radius + WALL_THICKNESS
shell_cavity_height = FLANGE_THICKNESS - 2 * WALL_THICKNESS
keyway_x = outer_radius - KEYWAY_OFFSET - KEYWAY_WIDTH / 2

base = s3d.cylinder("base", OUTER_DIAMETER, FLANGE_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
cavity = s3d.tube("cavity", shell_outer_radius * 2, shell_inner_radius * 2, shell_cavity_height)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(base, cavity)
keyway = s3d.at(s3d.box("keyway", KEYWAY_WIDTH, KEYWAY_DEPTH, FLANGE_THICKNESS), x=keyway_x)
s3d.cut(base, keyway)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
s3d.chamfer(base, CHAMFER_SIZE, edges="all")