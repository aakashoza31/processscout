import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
PLATE_THICKNESS = 10.0
POCKET_DEPTH = 6.0
POCKET_INSET = 4.0
HOLE_CLEARANCE = 8.5
CHAMFER_DISTANCE = 2.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 30.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 5.0

HEX_CIRCUM_DIAMETER = 2 * HEX_FLAT_TO_FLAT / math.sqrt(3)
INNER_HEX_DIAMETER = HEX_CIRCUM_DIAMETER - 2 * POCKET_INSET
VERTEX_RADIUS = HEX_CIRCUM_DIAMETER / 2 - 5.0
HEX_SIDE_COUNT = 6
HOLE_COUNT = 6
CUTTER_EXTRA_DEPTH = PLATE_THICKNESS

plate = s3d.extrude("Hexagonal Plate", s3d.polygon(HEX_SIDE_COUNT, HEX_CIRCUM_DIAMETER), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
s3d.pocket(plate, s3d.polygon(HEX_SIDE_COUNT, INNER_HEX_DIAMETER), depth=POCKET_DEPTH, on=plate.face("top"))

boss = s3d.cylinder("Central Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)

rib_cut_bottom = PLATE_THICKNESS - RIB_HEIGHT
cutter_bottom = rib_cut_bottom - CUTTER_EXTRA_DEPTH / 2
horizontal_cut = s3d.at(s3d.box("Horizontal Rib Cutter", RIB_SPACING, RIB_THICKNESS, RIB_HEIGHT + CUTTER_EXTRA_DEPTH), z=cutter_bottom)
vertical_cut = s3d.at(s3d.box("Vertical Rib Cutter", RIB_THICKNESS, RIB_SPACING, RIB_HEIGHT + CUTTER_EXTRA_DEPTH), z=cutter_bottom)
s3d.cut(plate, horizontal_cut, vertical_cut)

s3d.hole(plate, HOLE_CLEARANCE, on=s3d.ring(HOLE_COUNT, VERTEX_RADIUS))