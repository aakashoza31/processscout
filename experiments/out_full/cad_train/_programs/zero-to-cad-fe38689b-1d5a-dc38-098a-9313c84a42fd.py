import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
RING_THICKNESS = 4.0
RING_HEIGHT = 12.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 3.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 40.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
boss = s3d.cylinder("boss", BOSS_DIAMETER, PLATE_THICKNESS + BOSS_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(plate, boss)
ring_outer_radius = BOSS_DIAMETER / 2 + RING_THICKNESS + 5.0
ring = s3d.tube("ring", ring_outer_radius * 2, (ring_outer_radius - RING_THICKNESS) * 2, PLATE_THICKNESS + RING_HEIGHT)
s3d.join(plate, ring)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
rib1 = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=-PLATE_WIDTH / 2 + RIB_WIDTH / 2, y=-PLATE_LENGTH / 2 + RIB_THICKNESS / 2, z=PLATE_THICKNESS / 2)
rib2 = s3d.at(s3d.box("rib opposite", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=PLATE_WIDTH / 2 - RIB_WIDTH / 2, y=PLATE_LENGTH / 2 - RIB_THICKNESS / 2, z=PLATE_THICKNESS / 2)
s3d.join(plate, rib1, rib2)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + BOSS_HEIGHT + RING_HEIGHT + 3.0), z=-1.0)
s3d.cut(plate, slot)