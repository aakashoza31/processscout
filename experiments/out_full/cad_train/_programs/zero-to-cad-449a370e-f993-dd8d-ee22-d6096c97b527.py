import sand3d as s3d
import math
HUB_FLAT = 60.0
HUB_THICKNESS = 10.0
TRANSITION_LENGTH = 70.0
ROD_RADIUS = 15.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6
CHAMFER_SIZE = 1.0
HUB_RADIUS = HUB_FLAT / math.sqrt(3)
RIB_CENTER_RADIUS = ROD_RADIUS - RIB_THICKNESS / 2.0
RIB_EXTRA_DEPTH = RIB_THICKNESS
base_profile = s3d.at(s3d.polygon(6, HUB_RADIUS), rz=30)
top_profile = s3d.at(s3d.circle(2 * ROD_RADIUS), z=HUB_THICKNESS)
body = s3d.loft("body", base_profile, top_profile)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, TRANSITION_LENGTH + RIB_EXTRA_DEPTH), on=s3d.ring(RIB_COUNT, RIB_CENTER_RADIUS), z=HUB_THICKNESS - RIB_THICKNESS / 2.0)
s3d.join(body, ribs)