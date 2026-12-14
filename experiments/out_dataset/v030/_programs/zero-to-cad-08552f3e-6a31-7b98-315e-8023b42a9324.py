import sand3d as s3d
import math
OUTER_RADIUS = 30
HEIGHT = 80
SHELL_THICKNESS = 2
RIB_THICKNESS = 1.5
RIB_HEIGHT = 60
RIB_COUNT = 6
CHAMFER_SIZE = 0.5
PORT_RADIUS = 5

body = s3d.cylinder("body", OUTER_RADIUS * 2, HEIGHT)
body = s3d.at(body, z=-HEIGHT / 2)
rib_center_radius = OUTER_RADIUS - SHELL_THICKNESS - RIB_THICKNESS / 2
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), z=0)
ribs = s3d.at(ribs, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(body, ribs)
s3d.hole(body, PORT_RADIUS * 2, depth=HEIGHT + RIB_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="side", angle=30)