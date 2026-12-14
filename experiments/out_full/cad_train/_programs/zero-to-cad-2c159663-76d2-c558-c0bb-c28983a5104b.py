import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
CORNER_FILLET_RADIUS = 5.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 30.0
HOLE_DIAMETER = 10.0
COUNTERSINK_DIAMETER = 15.0
COUNTERSINK_ANGLE = 82.0
BOSS_DIAMETER = 20.0
BOSS_DEPTH = 4.0
RIB_WIDTH = 4.0
RIB_DEPTH = 4.0
RIB_SPACING = 12.0
EDGE_CHAMFER = 1.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=CORNER_FILLET_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, edges="top")
slots = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS)
s3d.at(slots, x=-SLOT_SPACING / 2)
slots_right = s3d.at(s3d.copy(slots), x=SLOT_SPACING / 2)
s3d.cut(base, slots, slots_right)
s3d.hole(base, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
pocket = s3d.cylinder("Boss pocket", BOSS_DIAMETER, BOSS_DEPTH)
s3d.at(pocket, z=BASE_THICKNESS - BOSS_DEPTH)
s3d.cut(base, pocket)
rib_count = int((BASE_WIDTH - RIB_SPACING) // (RIB_SPACING + RIB_WIDTH))
ribs = s3d.extrude("Rib pocket", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_DEPTH)
rib_frames = s3d.grid(1, rib_count, 0, RIB_SPACING + RIB_WIDTH).move(y=-BASE_WIDTH / 2 + RIB_SPACING + RIB_WIDTH / 2)
ribs = s3d.at(ribs, z=BASE_THICKNESS - RIB_DEPTH)
s3d.cut(base, s3d.at(ribs, on=rib_frames))