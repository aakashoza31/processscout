import sand3d as s3d
OUTER_DIA = 60
BODY_LEN = 80
SHOULDER_LEN = 15
INNER_DIA_LARGE = 30
INNER_DIA_SMALL = 15
FILLET_RADIUS = 5
HOLE_DIA = 8
RIB_THICKNESS = 3
RIB_HEIGHT = 20
RIB_WIDTH = 4
RIB_EMBED = 0.5
RIB_COUNT = 4
KEYWAY_WIDTH = 4
KEYWAY_DEPTH = 6
KEYWAY_LENGTH = 40
body = s3d.revolve("body", [(OUTER_DIA / 2, 0), (OUTER_DIA / 2, BODY_LEN), (INNER_DIA_SMALL / 2, BODY_LEN), (INNER_DIA_LARGE / 2, SHOULDER_LEN), (INNER_DIA_LARGE / 2, 0)])
s3d.fillet(body, FILLET_RADIUS, edges="all")
keyway_clearance = KEYWAY_DEPTH / 10
keyway = s3d.box("keyway", KEYWAY_DEPTH + keyway_clearance, KEYWAY_WIDTH, KEYWAY_LENGTH + 2 * keyway_clearance)
keyway = s3d.at(keyway, x=OUTER_DIA / 2 - KEYWAY_DEPTH / 2 + keyway_clearance / 2, z=BODY_LEN / 2)
s3d.cut(body, keyway)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIA / 2 + RIB_WIDTH / 2 - RIB_EMBED), z=0)
s3d.join(body, ribs)