import sand3d as s3d
import math

GEAR_HEIGHT = 30.0
BASE_RADIUS = 20.0
TIP_RADIUS = 10.0
HUB_RADIUS = 8.0
KEYWAY_WIDTH = 2.0
TOOTH_DEPTH = 2.0
TOOTH_COUNT = 15
CHAMFER_DIST = 0.5

body = s3d.revolve("gear_body", [(0, 0), (GEAR_HEIGHT, 0), (TIP_RADIUS, BASE_RADIUS), (0, BASE_RADIUS)])
hub = s3d.cylinder("hub", HUB_RADIUS * 2, GEAR_HEIGHT)
body = s3d.join(body, hub)
keyway = s3d.extrude("keyway_tool", s3d.rect(KEYWAY_WIDTH, HUB_RADIUS * 2), GEAR_HEIGHT + BASE_RADIUS)
keyway = s3d.at(keyway, z=-BASE_RADIUS / 2)
body = s3d.cut(body, keyway)
tooth_width = 0.6 * (BASE_RADIUS * ((360.0 / TOOTH_COUNT) * math.pi / 180.0))
tooth_tool = s3d.extrude("tooth_tool", s3d.rect(tooth_width, TOOTH_DEPTH), GEAR_HEIGHT)
tooth_tool = s3d.at(tooth_tool, z=-GEAR_HEIGHT / 2)
tooth_tools = s3d.at(tooth_tool, on=s3d.ring(TOOTH_COUNT, BASE_RADIUS - TOOTH_DEPTH / 2), rz=90)
body = s3d.cut(body, tooth_tools)
