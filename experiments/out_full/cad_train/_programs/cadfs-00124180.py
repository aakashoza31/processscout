import sand3d as s3d

RIM_OUTER_RADIUS = 55
RIM_INNER_RADIUS = 54.4
RIM_GROOVE_BOTTOM = 1
RIM_GROOVE_TOP = 5
PLATE_THICKNESS = 6
HUB_RADIUS = 10
BOSS_RADIUS = 5
BOSS_HEIGHT = 6
SPOKE_WIDTH = 5
SPOKE_INNER_RADIUS = HUB_RADIUS
SPOKE_OUTER_RADIUS = 50.0
SLOT_HALF_LENGTH = 2.82
SLOT_HALF_WIDTH = 1.825
SLOT_DEPTH = 8

plate = s3d.cylinder("Wheel", 2 * RIM_OUTER_RADIUS, PLATE_THICKNESS)
hub = s3d.cylinder("Hub", 2 * HUB_RADIUS, PLATE_THICKNESS)
s3d.join(plate, hub)
spoke_length = SPOKE_OUTER_RADIUS - SPOKE_INNER_RADIUS
spoke_center_radius = (SPOKE_OUTER_RADIUS + SPOKE_INNER_RADIUS) / 2
spoke = s3d.box("Spoke", spoke_length, SPOKE_WIDTH, PLATE_THICKNESS)
spokes = s3d.at(spoke, on=s3d.ring(3, spoke_center_radius, start=30))
s3d.join(plate, spokes)
groove = s3d.tube("Groove", 2 * RIM_OUTER_RADIUS, 2 * RIM_INNER_RADIUS, RIM_GROOVE_TOP - RIM_GROOVE_BOTTOM)
s3d.at(groove, z=RIM_GROOVE_BOTTOM)
s3d.cut(plate, groove)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)
slot_length = 2 * SLOT_HALF_LENGTH
slot_width = 2 * SLOT_HALF_WIDTH
slot = s3d.extrude("Slot", s3d.slot(slot_length, slot_width), SLOT_DEPTH)
s3d.at(slot, z=PLATE_THICKNESS + BOSS_HEIGHT - SLOT_DEPTH)
s3d.cut(plate, slot)
s3d.chamfer(plate, 2, angle=45)