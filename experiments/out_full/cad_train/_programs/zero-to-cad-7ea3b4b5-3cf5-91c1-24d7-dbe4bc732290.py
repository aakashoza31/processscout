import sand3d as s3d
import math

OUTER_DIAMETER = 100.0
PLATE_THICKNESS = 8.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 4.0
CHAMFER_SIZE = 1.0
EDGE_CLEARANCE = 5.0
HEX_FLAT_TO_FLAT = 8.0
HEX_DEPTH = PLATE_THICKNESS
NUM_HEX_HOLES = 12
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_HEIGHT_EXTRUDE = 2.0
BOSS_HEIGHT = 4.0
BOSS_RATIO = 0.5
THROUGH_HOLE_DIA = 5.0

outer_radius = OUTER_DIAMETER / 2
pocket_radius = POCKET_DIAMETER / 2
hex_circum_radius = HEX_FLAT_TO_FLAT / math.sqrt(3.0)
hole_circle_radius = outer_radius - EDGE_CLEARANCE - hex_circum_radius
boss_radius = pocket_radius * BOSS_RATIO
rib_center_radius = pocket_radius + (outer_radius - pocket_radius) / 2
cutter_extra_depth = PLATE_THICKNESS + BOSS_HEIGHT

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=30)
hex_holes = s3d.at(s3d.extrude("hex hole", s3d.polygon(6, hex_circum_radius), HEX_DEPTH), on=s3d.ring(NUM_HEX_HOLES, hole_circle_radius))
s3d.cut(plate, hex_holes)
boss = s3d.at(s3d.cylinder("boss", 2 * boss_radius, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT_EXTRUDE), on=s3d.ring(4, rib_center_radius), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
s3d.hole(plate, THROUGH_HOLE_DIA)
