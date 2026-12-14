import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
BOSS_FLAT_TO_FLAT = 12.0
BOSS_HEIGHT = 8.0
RIB_OUTER_DIAMETER = 40.0
RIB_GAP = 2.0
RIB_HEIGHT = 3.0
CLEARANCE_HOLE_DIA = 5.5
HOLE_OFFSET = 25.0
CHAMFER_SIZE = 1.0

plate = s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
boss_radius = BOSS_FLAT_TO_FLAT / math.sqrt(3)
boss = s3d.at(s3d.extrude("boss", s3d.polygon(6, boss_radius * 2), BOSS_HEIGHT), z=PLATE_THICKNESS)
rib_inner_radius = boss_radius + RIB_GAP
rib = s3d.at(s3d.extrude("rib", s3d.circle(RIB_OUTER_DIAMETER), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.hole(rib, 2 * rib_inner_radius, depth=RIB_HEIGHT)
s3d.join(plate, boss, rib)
s3d.hole(plate, CLEARANCE_HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
s3d.hole(plate, CLEARANCE_HOLE_DIA)