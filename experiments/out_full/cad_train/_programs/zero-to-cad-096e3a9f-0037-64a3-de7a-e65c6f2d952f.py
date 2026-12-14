import sand3d as s3d

CAP_OUTER_D = 60.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 5.0
BASE_FILLET = 2.0
VENT_HOLE_D = 8.0
VENT_HOLE_COUNT = 4
VENT_HOLE_RADIUS = 20.0
TOP_CAVITY_D = 30.0
TOP_CAVITY_DEPTH = 5.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 10.0
RIB_OUTWARD = 2.0

cap = s3d.cylinder("Cap", CAP_OUTER_D, CAP_HEIGHT)
hollow = s3d.at(s3d.cylinder("Hollow", CAP_OUTER_D - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, hollow)
s3d.hole(cap, TOP_CAVITY_D, depth=TOP_CAVITY_DEPTH, on=cap.face("top"))
s3d.hole(cap, VENT_HOLE_D, on=s3d.ring(VENT_HOLE_COUNT, VENT_HOLE_RADIUS))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_OUTWARD), z=CAP_HEIGHT / 2, on=s3d.ring(VENT_HOLE_COUNT, CAP_OUTER_D / 2 - WALL_THICKNESS / 2))
s3d.join(cap, ribs)
s3d.fillet(cap, BASE_FILLET, edges="bottom")