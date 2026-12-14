import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
SHELL_THICKNESS = 1.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 5.0
RIB_FILLET_RADIUS = 0.5
VENT_DIAMETER = 5.0
VENT_OFFSET = 0.0
CHAMFER_SIZE = 0.5

shell_inner_length = OUTER_LENGTH - 2 * SHELL_THICKNESS
shell_inner_width = OUTER_WIDTH - 2 * SHELL_THICKNESS
rib_inner_length = OUTER_LENGTH - 2 * RIB_OFFSET
rib_inner_width = OUTER_WIDTH - 2 * RIB_OFFSET
base = s3d.extrude("Shell", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, chamfer=CHAMFER_SIZE), OUTER_HEIGHT)
cavity = s3d.extrude("Shell cavity", s3d.rect(shell_inner_length, shell_inner_width, chamfer=CHAMFER_SIZE), OUTER_HEIGHT)
s3d.cut(base, cavity)
rib_outer = s3d.at(s3d.extrude("Rib", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, r=RIB_FILLET_RADIUS), RIB_HEIGHT), z=OUTER_HEIGHT)
rib_opening = s3d.at(s3d.extrude("Rib opening", s3d.rect(rib_inner_length, rib_inner_width, r=RIB_FILLET_RADIUS), RIB_HEIGHT + 2 * SHELL_THICKNESS), z=OUTER_HEIGHT - SHELL_THICKNESS)
s3d.cut(rib_outer, rib_opening)
s3d.join(base, rib_outer)
s3d.hole(base, VENT_DIAMETER, on=s3d.Frame((OUTER_LENGTH / 2, VENT_OFFSET, OUTER_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))