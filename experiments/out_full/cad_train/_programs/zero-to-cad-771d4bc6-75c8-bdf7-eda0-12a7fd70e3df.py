import sand3d as s3d

OVERALL_HEIGHT = 80
BASE_RADIUS = 30
TOP_RADIUS = 10
WALL_THICKNESS = 4
PORT_RADIUS = 8
PORT_LENGTH = 30
PORT_CHAMFER = 1
THREAD_CLEARANCE = 0.8
FLANGE_HEIGHT = 8
FLANGE_OUTER_RADIUS = 35
FLANGE_HOLE_RADIUS = 3
RIB_THICKNESS = 2
RIB_HEIGHT = 12
RIB_COUNT = 4
CHAMFER_DISTANCE = 1

shell = s3d.cone("shell", BASE_RADIUS * 2, OVERALL_HEIGHT, d2=TOP_RADIUS * 2)
inner = s3d.cone("inner shell", (BASE_RADIUS - WALL_THICKNESS) * 2, OVERALL_HEIGHT + 2 * WALL_THICKNESS, d2=(TOP_RADIUS - WALL_THICKNESS) * 2)
s3d.cut(shell, s3d.at(inner, z=-WALL_THICKNESS / 2))

flange = s3d.cylinder("flange", FLANGE_OUTER_RADIUS * 2, FLANGE_HEIGHT)
flange_bore = s3d.cylinder("flange bore", (BASE_RADIUS - WALL_THICKNESS) * 2, FLANGE_HEIGHT)
s3d.cut(flange, flange_bore)
s3d.hole(flange, FLANGE_HOLE_RADIUS * 2, depth=FLANGE_HEIGHT, on=s3d.ring(6, FLANGE_OUTER_RADIUS - 5))
s3d.join(shell, flange)

rib = s3d.box("rib", RIB_THICKNESS, WALL_THICKNESS * 2, RIB_HEIGHT)
ribs = s3d.at(rib, z=OVERALL_HEIGHT / 2 - RIB_HEIGHT / 2, on=s3d.ring(RIB_COUNT, (BASE_RADIUS + TOP_RADIUS) / 2 - RIB_THICKNESS / 2))
s3d.join(shell, ribs)