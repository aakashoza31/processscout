import sand3d as s3d
OUTER_DIAMETER = 80
INNER_DIAMETER_START = 30
INNER_DIAMETER_END = 45
COUPLER_LENGTH = 70
WALL_THICKNESS = 10
MOUNT_HOLE_DIAMETER = 8
MOUNT_HOLE_OFFSET = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
GROOVE_DEPTH = 3
RIB_THICKNESS = WALL_THICKNESS
RIB_HEIGHT = 20
OUTER_RADIUS = OUTER_DIAMETER / 2
INNER_CAVITY_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CAVITY_LENGTH = COUPLER_LENGTH - 2 * WALL_THICKNESS
HOLE_EXTRA_DEPTH = OUTER_DIAMETER
coupler = s3d.at(s3d.cylinder("Coupler", OUTER_DIAMETER, COUPLER_LENGTH), y=COUPLER_LENGTH / 2, z=OUTER_RADIUS, rx=90)
coupler = s3d.fillet(coupler, WALL_THICKNESS, edges="top bottom")
cavity = s3d.at(s3d.cylinder("Cavity cutter", INNER_CAVITY_RADIUS * 2, CAVITY_LENGTH), y=COUPLER_LENGTH / 2 - WALL_THICKNESS, z=OUTER_RADIUS, rx=90)
coupler = s3d.cut(coupler, cavity)
hole_tool = s3d.at(s3d.cylinder("Mount hole cutter", MOUNT_HOLE_DIAMETER, HOLE_EXTRA_DEPTH), y=COUPLER_LENGTH / 2, z=OUTER_RADIUS, rx=90)
coupler = s3d.cut(coupler, s3d.at(hole_tool, x=MOUNT_HOLE_OFFSET), s3d.at(s3d.copy(hole_tool), x=-MOUNT_HOLE_OFFSET))
groove_outer = s3d.at(s3d.cylinder("Groove outer cutter", OUTER_DIAMETER, GROOVE_DEPTH), y=COUPLER_LENGTH / 2, z=OUTER_RADIUS, rx=90)
groove_inner = s3d.at(s3d.cylinder("Groove inner cutter", INNER_CAVITY_RADIUS * 2, GROOVE_DEPTH + WALL_THICKNESS), y=COUPLER_LENGTH / 2, z=OUTER_RADIUS, rx=90)
groove = s3d.cut(groove_outer, groove_inner)
coupler = s3d.cut(coupler, groove)
rib = s3d.at(s3d.box("Internal rib", RIB_THICKNESS, RIB_HEIGHT, WALL_THICKNESS), x=INNER_CAVITY_RADIUS + RIB_THICKNESS / 2 - 1, y=COUPLER_LENGTH / 2 - RIB_HEIGHT / 2, z=OUTER_RADIUS - WALL_THICKNESS / 2)
coupler = s3d.join(coupler, rib)