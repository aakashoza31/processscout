import sand3d as s3d

LATCH_BODY_RADIUS = 15.0
LATCH_BODY_LENGTH = 30.0
LATCH_PROFILE_HEIGHT = 20.0
COLLAR_RADIUS = 20.0
COLLAR_WIDTH = 5.0
KNURL_PITCH = 2.5
KNURL_DEPTH = 0.8
KNURL_HEIGHT = 4.0
CLEARANCE_HOLE_DIAMETER = 2.5
CHAMFER_DISTANCE = 0.5

latch = s3d.revolve("Latch", [(0, 0), (LATCH_BODY_RADIUS, 0), (LATCH_BODY_RADIUS, LATCH_PROFILE_HEIGHT), (COLLAR_RADIUS, LATCH_PROFILE_HEIGHT + COLLAR_WIDTH), (0, LATCH_PROFILE_HEIGHT + COLLAR_WIDTH)])
s3d.chamfer(latch, CHAMFER_DISTANCE, edges="all")
side_bore = s3d.Frame((0, 0, 8), normal=(1, 0, 0), up=(0, 0, 1))
upper_bore = s3d.Frame((0, 0, 22), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(latch, CLEARANCE_HOLE_DIAMETER, depth=45, on=[side_bore, upper_bore])