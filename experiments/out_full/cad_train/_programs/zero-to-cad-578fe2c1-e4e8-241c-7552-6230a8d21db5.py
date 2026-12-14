import sand3d as s3d
import math

BLOCK_WIDTH = 80.0
BLOCK_DEPTH = 30.0
BLOCK_HEIGHT = 12.0
SECTOR_ANGLE_DEG = 100.0
SECTOR_RADIUS = 60.0
HOLE_DIAMETER = 6.0
INNER_FILLET_RADIUS = 1.0

plate = s3d.extrude("ArcBlock", s3d.rect(BLOCK_WIDTH, BLOCK_DEPTH), BLOCK_HEIGHT)
sector_tip_x = BLOCK_WIDTH / 2.0 + SECTOR_RADIUS * math.cos(math.radians(SECTOR_ANGLE_DEG))
sector_tip_y = SECTOR_RADIUS * math.sin(math.radians(SECTOR_ANGLE_DEG))
cut_profile = s3d.poly([(BLOCK_WIDTH / 2.0, 0), (BLOCK_WIDTH / 2.0, BLOCK_DEPTH / 2.0), (sector_tip_x, sector_tip_y)])
cutter = s3d.extrude("SectorCutter", cut_profile, BLOCK_HEIGHT)
s3d.cut(plate, cutter)
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame(( (BLOCK_WIDTH / 2.0 - 10.0) * math.cos(math.radians(SECTOR_ANGLE_DEG / 4.0)) - BLOCK_WIDTH / 2.0, (BLOCK_WIDTH / 2.0 - 10.0) * math.sin(math.radians(SECTOR_ANGLE_DEG / 4.0)), 0))])
s3d.fillet(plate, INNER_FILLET_RADIUS, edges="side")