import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
RING_HEIGHT = 12.0
BOTTOM_THICKNESS = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
SLOT_WIDTH = 6.0
SLOT_MARGIN = 4.0
NUM_SLOTS = 8
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 0.5
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_ANGLE = 45.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
slot_depth = outer_radius - inner_radius - 2 * SLOT_MARGIN
slot_position = inner_radius + SLOT_MARGIN + slot_depth / 2
hole_distance = inner_radius - 5.0
cut_extra = BOTTOM_THICKNESS + RING_HEIGHT
slot_height = RING_HEIGHT + cut_extra

spacer = s3d.cylinder("spacer", OUTER_DIAMETER, RING_HEIGHT)
s3d.hole(spacer, INNER_DIAMETER, depth=RING_HEIGHT - BOTTOM_THICKNESS, on=(0, 0, BOTTOM_THICKNESS))
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(spacer, boss)
slot_tool = s3d.at(s3d.box("slot", SLOT_WIDTH, slot_depth, slot_height), z=slot_height / 2 - cut_extra / 2, on=s3d.ring(NUM_SLOTS, slot_position))
s3d.cut(spacer, slot_tool)
s3d.hole(spacer, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, hole_distance, start=MOUNT_HOLE_OFFSET_ANGLE))
s3d.chamfer(spacer, CHAMFER_DISTANCE, angle=20)
s3d.fillet(spacer, FILLET_RADIUS)
