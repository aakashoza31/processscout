import sand3d as s3d
import math

OVERALL_DIA = 80
WALL_THK = 4
HEIGHT = 30
RIB_HEIGHT = 4
RIB_WIDTH = 3
POCKET_DEPTH = 20
POCKET_TAPER_ANGLE = 5

outer = s3d.cylinder("Housing", OVERALL_DIA, HEIGHT)
rib = s3d.at(s3d.cylinder("Rib", OVERALL_DIA + 2 * RIB_WIDTH, RIB_HEIGHT), z=(HEIGHT - RIB_HEIGHT) / 2)
s3d.join(outer, rib)
base_radius = OVERALL_DIA / 2 - WALL_THK - 0.5
taper_offset = POCKET_DEPTH * math.tan(math.radians(POCKET_TAPER_ANGLE))
top_radius = max(base_radius - taper_offset, 0.5)
pocket = s3d.extrude("Tapered pocket", s3d.circle(2 * base_radius), POCKET_DEPTH, taper=POCKET_TAPER_ANGLE, on=s3d.Frame((0, 0, HEIGHT - POCKET_DEPTH)))
s3d.cut(outer, pocket)