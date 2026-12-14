import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 3.0
RIB_SPACING = 15.0
VENT_SLOT_WIDTH = 30.0
VENT_SLOT_HEIGHT = 10.0
CHAMFER_DISTANCE = 0.8

inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
rib_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
rib_center_x = inner_length / 2 - RIB_THICKNESS / 2
rib_length_y = inner_width - RIB_SPACING

base = s3d.extrude("Shell", s3d.rect(OUTER_LENGTH, OUTER_WIDTH), OUTER_HEIGHT)
inside = s3d.at(s3d.extrude("Interior cutter", s3d.rect(inner_length, inner_width), OUTER_HEIGHT + WALL_THICKNESS), z=-WALL_THICKNESS / 2)
s3d.cut(base, inside)
vent = s3d.at(s3d.box("Vent cutter", WALL_THICKNESS + 2 * CHAMFER_DISTANCE, VENT_SLOT_HEIGHT, VENT_SLOT_WIDTH), x=OUTER_LENGTH / 2 - WALL_THICKNESS / 2, z=OUTER_HEIGHT / 2 - VENT_SLOT_WIDTH / 2)
s3d.cut(base, vent)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length_y, rib_height), z=WALL_THICKNESS)
ribs = s3d.at(rib, on=[s3d.Frame((-rib_center_x, 0, 0)), s3d.Frame((rib_center_x, 0, 0))])
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)