import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 30
COLUMN_HEIGHT = 80
WALL_THICKNESS = 2
CHAMFER_DISTANCE = 1
RIB_THICKNESS = 3
RIB_WIDTH = 10
RIB_HEIGHT = COLUMN_HEIGHT * 0.6
RIB_COUNT = 6
CIRCUMRADIUS = HEX_FLAT_TO_FLAT / 2
APOTHEM = CIRCUMRADIUS * math.cos(math.radians(30))
INNER_RADIUS = (APOTHEM - WALL_THICKNESS) / math.cos(math.radians(30))
INNER_OFFSET = HEX_FLAT_TO_FLAT / 2 - WALL_THICKNESS - RIB_THICKNESS / 2

body = s3d.at(s3d.extrude("Column", s3d.polygon(6, HEX_FLAT_TO_FLAT), COLUMN_HEIGHT), rz=30)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")
cavity = s3d.at(s3d.extrude("Cavity", s3d.polygon(6, INNER_RADIUS * 2), COLUMN_HEIGHT), z=WALL_THICKNESS, rz=30)
s3d.cut(body, cavity)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, INNER_OFFSET))
s3d.join(body, ribs)