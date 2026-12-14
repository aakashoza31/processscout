import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
SPACER_HEIGHT = 30.0
VENT_HOLE_DIA = 8.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_RADIUS = 30.0
CHAMFER_SIZE = 0.5

wall = (OUTER_DIAMETER - INNER_DIAMETER) / 2
vent_radius = INNER_DIAMETER / 2 + wall / 2
cavity_height = SPACER_HEIGHT - 2 * wall
cutter_height = SPACER_HEIGHT + 2 * wall

spacer = s3d.cylinder("Spacer", OUTER_DIAMETER, SPACER_HEIGHT)
s3d.cut(spacer, s3d.at(s3d.cylinder("Inner cavity", INNER_DIAMETER, cavity_height), z=wall))
s3d.hole(spacer, VENT_HOLE_DIA, on=(vent_radius, 0))
s3d.hole(spacer, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
s3d.chamfer(spacer, CHAMFER_SIZE, edges="top")