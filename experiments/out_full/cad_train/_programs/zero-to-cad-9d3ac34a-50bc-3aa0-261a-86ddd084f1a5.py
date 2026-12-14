import sand3d as s3d
OUTER_DIAMETER = 80
BODY_HEIGHT = 80
LIP_HEIGHT = 5
LIP_EXTENSION = 4
WALL_THICKNESS = 2
THREAD_PITCH = 5
THREAD_DEPTH = 1.5
THREAD_HEIGHT = 12
FILLET_RADIUS = 1
body = s3d.cylinder("body", OUTER_DIAMETER, BODY_HEIGHT)
lip = s3d.at(s3d.cylinder("lip", OUTER_DIAMETER + 2 * LIP_EXTENSION, LIP_HEIGHT), z=BODY_HEIGHT)
s3d.join(body, lip)
s3d.fillet(body, FILLET_RADIUS, edges="all")
cavity_height = BODY_HEIGHT + LIP_HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, cavity_height), z=WALL_THICKNESS)
s3d.cut(body, cavity)
thread_center_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS - THREAD_DEPTH / 2
thread_cutter_height = THREAD_HEIGHT + 2 * WALL_THICKNESS
thread = s3d.extrude("thread cutter", s3d.rect(THREAD_PITCH, THREAD_DEPTH), thread_cutter_height, twist=360 * THREAD_HEIGHT / THREAD_PITCH, on=s3d.Frame((thread_center_radius, 0, BODY_HEIGHT - WALL_THICKNESS)))
s3d.cut(body, thread)