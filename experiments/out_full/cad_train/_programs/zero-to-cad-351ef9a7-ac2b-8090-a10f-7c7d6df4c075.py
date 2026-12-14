import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
BASE_THICKNESS = 8.0
RIM_HEIGHT = 12.0
RIM_FILLET_RADIUS = 1.0
CUP_DIAMETER = 30.0
CUP_DEPTH = 6.0
SHELL_THICKNESS = 2.0
RIB_WIDTH = 2.0
RIB_DEPTH = 4.0
RIB_SPACING = 10.0
outer_radius = OUTER_DIAMETER / 2
height = BASE_THICKNESS + RIM_HEIGHT
inner_radius = outer_radius - SHELL_THICKNESS
rib_count = int(math.floor(2 * math.pi * inner_radius / RIB_SPACING))
body = s3d.cylinder("Part", OUTER_DIAMETER, height)
cavity = s3d.at(s3d.cylinder("Cavity", inner_radius * 2, height - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, CUP_DIAMETER, depth=CUP_DEPTH, on=(0, 0, height))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, height), z=0, on=s3d.ring(rib_count, inner_radius - RIB_WIDTH / 2))
s3d.join(body, ribs)
s3d.fillet(body, RIM_FILLET_RADIUS, edges="top")