import sand3d as s3d
OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 3.0
FILLET_RADIUS = 0.5
CHAMFER_DIST = 0.3
MOUNTING_HOLE_DIA = 4.0
HOLE_OFFSET_FACTOR = 0.7
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 2.0
RIB_HEIGHT = 1.0
RIB_WIDTH = 5.0
EDGE_SLOT_WIDTH = 5.0
EDGE_SLOT_LENGTH = 10.0
outer_radius = OUTER_DIAMETER / 2
hole_offset = outer_radius * HOLE_OFFSET_FACTOR
boolean_clearance = PLATE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT
slot_center_offset = outer_radius - EDGE_SLOT_LENGTH / 2 - CHAMFER_DIST
plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH)
s3d.hole(plate, MOUNTING_HOLE_DIA, depth=boolean_clearance, on=s3d.ring(4, hole_offset))
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.fillet(boss, FILLET_RADIUS, edges="top")
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)
rib = s3d.box("underside_rib", RIB_WIDTH, OUTER_DIAMETER * 0.5, RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(plate, rib)
slot = s3d.box("edge_slot", EDGE_SLOT_LENGTH, EDGE_SLOT_WIDTH, PLATE_THICKNESS)
slot = s3d.at(slot, x=slot_center_offset)
s3d.cut(plate, slot)