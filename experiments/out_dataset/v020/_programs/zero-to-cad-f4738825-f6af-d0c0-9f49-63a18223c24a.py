import sand3d as s3d
import math

BASE_SIDE_LENGTH = 40.0
BASE_THICKNESS = 5.0
DOME_HEIGHT = 60.0
DOME_RADIUS = 30.0
TOP_CAP_THICKNESS = 6.0
CHAMFER_DISTANCE = 3.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = DOME_HEIGHT - BASE_THICKNESS
RIB_COUNT = 4

base = s3d.extrude("base", s3d.polygon(5, BASE_SIDE_LENGTH), BASE_THICKNESS)
body = s3d.loft("loft body", s3d.at(s3d.polygon(5, BASE_SIDE_LENGTH), z=BASE_THICKNESS), s3d.at(s3d.circle(2 * DOME_RADIUS), z=DOME_HEIGHT))
cap = s3d.extrude("top cap", s3d.polygon(6, 2 * DOME_RADIUS), TOP_CAP_THICKNESS, taper=math.degrees(math.atan(CHAMFER_DISTANCE / TOP_CAP_THICKNESS)))
cap = s3d.at(cap, z=DOME_HEIGHT - BASE_THICKNESS / 100)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT + BASE_THICKNESS / 2), y=DOME_RADIUS - RIB_THICKNESS / 2, z=BASE_THICKNESS - BASE_THICKNESS / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0))
result = s3d.join(base, body, cap, ribs)
