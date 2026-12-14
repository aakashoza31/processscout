import sand3d as s3d

BASE_WIDTH = 45.0
BASE_DEPTH = 30.0
BRACKET_THICKNESS = 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 20.0
FILLET_RADIUS = 0.6
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 15.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 4.0
SLOT_DEPTH = 3.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 5.0
HOLE_CIRCLE_RADIUS = BOSS_RADIUS - 2.0
INNER_RING_RADIUS = BOSS_RADIUS + 2.0
OUTER_RING_RADIUS = INNER_RING_RADIUS + 8.0
RING_HEIGHT = BRACKET_THICKNESS + 2.0

plate = s3d.box("Base plate", BASE_WIDTH, BASE_DEPTH, BRACKET_THICKNESS)
outer = s3d.cylinder("Outer ring", OUTER_RING_RADIUS * 2, RING_HEIGHT)
inner = s3d.cylinder("Ring opening", INNER_RING_RADIUS * 2, RING_HEIGHT + BRACKET_THICKNESS)
s3d.cut(outer, inner)
cone = s3d.cone("Ring centre", INNER_RING_RADIUS * 2, RING_HEIGHT)
ring = s3d.join(outer, cone)
ring = s3d.at(ring, z=BRACKET_THICKNESS / 2)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
boss = s3d.fillet(boss, FILLET_RADIUS, edges="top")
boss = s3d.at(boss, z=BRACKET_THICKNESS / 2)
part = s3d.join(plate, ring, boss)
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET))
slot = s3d.box("Underside slot tool", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH)
slot = s3d.at(slot, z=(BRACKET_THICKNESS-SLOT_DEPTH)/2)
s3d.cut(part, slot)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(12, HOLE_CIRCLE_RADIUS).move(z=BRACKET_THICKNESS/2 + BOSS_HEIGHT - HOLE_DEPTH))