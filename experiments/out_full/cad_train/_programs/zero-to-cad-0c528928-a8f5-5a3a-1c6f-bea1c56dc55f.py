import sand3d as s3d

OUTER_RADIUS = 30
INNER_RADIUS = 10
BODY_LENGTH = 60
FLANGE_OUTER_RADIUS = 45
FLANGE_THICKNESS = 10
SHELL_THICKNESS = 2
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 30
CHAMFER_DISTANCE = 1

body = s3d.cylinder("Valve actuator housing", OUTER_RADIUS * 2, BODY_LENGTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_OUTER_RADIUS * 2, FLANGE_THICKNESS), z=BODY_LENGTH)
s3d.join(body, flange)
cavity_height = BODY_LENGTH + FLANGE_THICKNESS - SHELL_THICKNESS * 2
cavity = s3d.at(s3d.cylinder("Interior cavity", (OUTER_RADIUS - SHELL_THICKNESS) * 2, cavity_height), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
bore = s3d.cylinder("Bore", (INNER_RADIUS - SHELL_THICKNESS) * 2, BODY_LENGTH + SHELL_THICKNESS * 4)
s3d.cut(body, bore)
holes = s3d.at(s3d.cylinder("Mounting hole", MOUNT_HOLE_DIAMETER, FLANGE_THICKNESS + SHELL_THICKNESS * 4), on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS), z=BODY_LENGTH)
s3d.cut(body, holes)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=45)