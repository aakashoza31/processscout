import sand3d as s3d

OUTER_DIAMETER = 70.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
CENTRAL_HOLE_DIAMETER = 15.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_RADIUS = 20.0
MOUNT_HOLE_COUNT = 4
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 1.5
POCKET_MARGIN = 10.0
POCKET_DEPTH = 5.0

pocket_width = OUTER_DIAMETER - 2 * WALL_THICKNESS - 2 * POCKET_MARGIN
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity_tool = s3d.at(s3d.cylinder("cavity", 2 * inner_radius, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity_tool)
rim = s3d.at(s3d.tube("raised rim", OUTER_DIAMETER + 2 * RIB_THICKNESS, OUTER_DIAMETER, RIB_HEIGHT), z=CAP_HEIGHT - RIB_HEIGHT)
s3d.join(cap, rim)
s3d.hole(cap, CENTRAL_HOLE_DIAMETER)
s3d.hole(cap, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
s3d.pocket(cap, s3d.rect(pocket_width, pocket_width), depth=POCKET_DEPTH, on=cap.face("bottom"))
s3d.chamfer(cap, CHAMFER_DISTANCE, angle=30)
s3d.fillet(cap, FILLET_RADIUS)
