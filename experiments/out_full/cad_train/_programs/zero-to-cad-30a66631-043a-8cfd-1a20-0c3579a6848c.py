import sand3d as s3d
OUTER_DIAMETER = 80
LIP_EXTENSION = 10
LIP_HEIGHT = 8
TOTAL_HEIGHT = 60
WALL_THICKNESS = 4
HOLE_DIAMETER = 10
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 5
RIB_THICKNESS = 2
RIB_HEIGHT = 6
RIB_SPACING_ANGLE = 45
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_OFFSET = 12
outer_radius = OUTER_DIAMETER / 2
main_body_height = TOTAL_HEIGHT - LIP_HEIGHT
body = s3d.cylinder("body", OUTER_DIAMETER, main_body_height)
lip = s3d.at(s3d.cylinder("lip", OUTER_DIAMETER + 2 * LIP_EXTENSION, LIP_HEIGHT), z=main_body_height)
s3d.join(body, lip)
s3d.fillet(body, FILLET_RADIUS)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, TOTAL_HEIGHT), z=-WALL_THICKNESS / 2)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=(outer_radius - MOUNT_HOLE_OFFSET, 0))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(8, outer_radius), z=(main_body_height - RIB_HEIGHT) / 2)
s3d.join(body, ribs)