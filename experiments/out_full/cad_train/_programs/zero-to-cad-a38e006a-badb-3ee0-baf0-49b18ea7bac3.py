import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
DISC_THICKNESS = 12.0
SLOT_RADIAL_DEPTH = 6.0
SLOT_AXIAL_WIDTH = 8.0
CHAMFER_DISTANCE = 1.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
BOSS_OFFSET_MARGIN = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
half_thickness = DISC_THICKNESS / 2
half_slot_width = SLOT_AXIAL_WIDTH / 2
slot_inner_radius = outer_radius - SLOT_RADIAL_DEPTH
boss_offset = outer_radius - BOSS_DIAMETER / 2 - BOSS_OFFSET_MARGIN

base = s3d.revolve("Disc", [
    (outer_radius - CHAMFER_DISTANCE, 0),
    (outer_radius, CHAMFER_DISTANCE),
    (outer_radius, DISC_THICKNESS - CHAMFER_DISTANCE),
    (outer_radius - CHAMFER_DISTANCE, DISC_THICKNESS),
    (inner_radius + CHAMFER_DISTANCE, DISC_THICKNESS),
    (inner_radius, DISC_THICKNESS - CHAMFER_DISTANCE),
    (inner_radius, CHAMFER_DISTANCE),
    (inner_radius + CHAMFER_DISTANCE, 0),
])
slot = s3d.revolve("PeripheralSlot", [
    (slot_inner_radius, half_thickness - half_slot_width),
    (outer_radius, half_thickness - half_slot_width),
    (outer_radius, half_thickness + half_slot_width),
    (slot_inner_radius, half_thickness + half_slot_width),
])
s3d.cut(base, slot)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_offset, z=DISC_THICKNESS)
s3d.join(base, boss)