import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 20.0
BASE_THICKNESS = 8.0
SHELL_THICKNESS = 2.0
LOUVER_WIDTH = 4.0
LOUVER_HEIGHT = 6.0
NUM_LOUVER = 12
CHAMFER_DIST = 0.5
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_PITCH = 30.0

base = s3d.extrude("Ring", s3d.circle(2 * OUTER_RADIUS), BASE_THICKNESS)
s3d.cut(base, s3d.extrude("opening", s3d.circle(2 * INNER_RADIUS), BASE_THICKNESS))
cavity_outer = s3d.extrude("cavity outer", s3d.circle(2 * (OUTER_RADIUS - SHELL_THICKNESS)), BASE_THICKNESS - 2 * SHELL_THICKNESS, on=s3d.Frame((0, 0, SHELL_THICKNESS)))
cavity_inner = s3d.extrude("cavity inner", s3d.circle(2 * (INNER_RADIUS + SHELL_THICKNESS)), BASE_THICKNESS - 2 * SHELL_THICKNESS, on=s3d.Frame((0, 0, SHELL_THICKNESS)))
s3d.cut(cavity_outer, cavity_inner)
s3d.cut(base, cavity_outer)
slot = s3d.box("louver slot", LOUVER_WIDTH, LOUVER_HEIGHT, 2 * SHELL_THICKNESS)
s3d.cut(base, s3d.at(slot, on=s3d.ring(NUM_LOUVER, OUTER_RADIUS + SHELL_THICKNESS / 2), z=0))
s3d.chamfer(base, CHAMFER_DIST, angle=30)
