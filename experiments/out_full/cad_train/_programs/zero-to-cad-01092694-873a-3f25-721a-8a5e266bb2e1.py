import sand3d as s3d
import math

OUTER_FLAT_TO_FLAT = 80.0
CAP_THICKNESS = 12.0
RIB_OUTER_EXTENSION = 6.0
RIB_HEIGHT = 3.0
HOLE_DIAMETER = 5.0
HOLE_PITCH = 18.0
HOLE_ROWS = 2
HOLE_COLS = 3
CHAMFER_SIZE = 0.8
CENTRAL_BOSS_DIAMETER = 20.0
CENTRAL_BOSS_HEIGHT = 5.0

outer_radius = OUTER_FLAT_TO_FLAT / (2 * math.cos(math.pi / 8))
outer_rib_radius = outer_radius + RIB_OUTER_EXTENSION
polygon_radius = outer_radius / 2
rib_polygon_radius = outer_rib_radius / 2

base = s3d.at(s3d.extrude("cap", s3d.polygon(8, 2 * polygon_radius), CAP_THICKNESS), rz=22.5)
rib = s3d.at(s3d.extrude("peripheral_rib", s3d.polygon(8, 2 * rib_polygon_radius), RIB_HEIGHT), rz=22.5, z=CAP_THICKNESS - RIB_HEIGHT)
s3d.join(base, rib)
boss = s3d.extrude("central_boss", s3d.circle(CENTRAL_BOSS_DIAMETER), CENTRAL_BOSS_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH, HOLE_PITCH))