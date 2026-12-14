import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
EDGE_FILLET_RADIUS = 2.0
BOSS_HEX_FLAT_TO_FLAT = 20.0
BOSS_HEIGHT = 15.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 30.0
HOLE_OFFSET_Y = 20.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 90.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 20.0
POCKET_DEPTH = 4.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 4.0

slot_length = PLATE_WIDTH * 0.6
num_ribs_x = int((PLATE_LENGTH - RIB_SPACING) // RIB_SPACING) + 1
num_ribs_y = int((PLATE_WIDTH - RIB_SPACING) // RIB_SPACING) + 1
boss_radius = BOSS_HEX_FLAT_TO_FLAT / 2
pocket_radius = BOSS_HEX_FLAT_TO_FLAT * 0.6 / 2
countersink_depth = (COUNTERSINK_DIAMETER / 2 - HOLE_DIAMETER / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))

plate = s3d.at(s3d.extrude("base_plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS), z=RIB_HEIGHT)
boss = s3d.at(s3d.extrude("hex_boss", s3d.polygon(6, BOSS_HEX_FLAT_TO_FLAT / math.cos(math.radians(30))), BOSS_HEIGHT - CHAMFER_DISTANCE), z=RIB_HEIGHT, rz=30)
boss_top = s3d.at(s3d.extrude("boss_bevel", s3d.polygon(6, (boss_radius - CHAMFER_DISTANCE) / math.cos(math.radians(30))), CHAMFER_DISTANCE, taper=45), z=RIB_HEIGHT + BOSS_HEIGHT - CHAMFER_DISTANCE, rz=30)
s3d.join(plate, boss, boss_top)

ribs = s3d.at(s3d.box("underside_rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(num_ribs_x, num_ribs_y, RIB_SPACING, RIB_SPACING))
s3d.join(plate, ribs)

s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET_X, PLATE_WIDTH - 2 * HOLE_OFFSET_Y).move(z=RIB_HEIGHT + PLATE_THICKNESS), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))

pocket = s3d.at(s3d.extrude("hex_pocket_tool", s3d.polygon(6, pocket_radius * 2), POCKET_DEPTH), z=RIB_HEIGHT + PLATE_THICKNESS - POCKET_DEPTH)
s3d.cut(plate, pocket)

slot_center_x = PLATE_LENGTH / 2 - EDGE_FILLET_RADIUS - SLOT_WIDTH / 2
slot = s3d.at(s3d.box("clearance_slot_tool", SLOT_WIDTH, slot_length, PLATE_THICKNESS + BOSS_HEIGHT), x=slot_center_x, z=RIB_HEIGHT)
s3d.cut(plate, slot)
