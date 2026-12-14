import sand3d as s3d

INNER_RADIUS = 30
SHELL_THICKNESS = 5
OUTER_RADIUS = INNER_RADIUS + SHELL_THICKNESS
HEIGHT = 70
RIB_HEIGHT = 15
RIB_EXTENSION = 3
RIB_BASE_Z = 20
VENT_WIDTH = 30
VENT_HEIGHT = 12
VENT_ANGLE = 45
CHAMFER_SIZE = 1.5
HOLE_DIA = 5
HOLE_OFFSET = 15
BOOLEAN_OVERLAP = 0.01
CUTTER_EXTRA = SHELL_THICKNESS * 2 + BOOLEAN_OVERLAP

shell = s3d.cylinder("Shell", 2 * OUTER_RADIUS, HEIGHT)
cavity = s3d.at(s3d.cylinder("Inner cavity", 2 * INNER_RADIUS, HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(shell, cavity)
rib = s3d.tube("Rib", 2 * (INNER_RADIUS + RIB_EXTENSION), 2 * INNER_RADIUS, RIB_HEIGHT)
rib = s3d.at(rib, z=RIB_BASE_Z)
s3d.join(shell, rib)
s3d.chamfer(shell, CHAMFER_SIZE, edges="all", angle=30)
s3d.hole(shell, HOLE_DIA, on=[s3d.Frame((HOLE_OFFSET, 0, HEIGHT)), s3d.Frame((-HOLE_OFFSET, 0, HEIGHT))])
vent = s3d.extrude("Vent cutter", s3d.rect(VENT_WIDTH, VENT_HEIGHT), 2 * SHELL_THICKNESS + 0.1, both=True)
vent = s3d.at(vent, x=OUTER_RADIUS - SHELL_THICKNESS / 2, y=HEIGHT / 2, rz=VENT_ANGLE)
s3d.cut(shell, vent)