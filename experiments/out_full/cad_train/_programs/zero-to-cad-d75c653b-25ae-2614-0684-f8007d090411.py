import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 70.0
COVER_HEIGHT = 12.0
LATCH_WIDTH = 20.0
LATCH_THICKNESS = 4.0
LATCH_HEIGHT = 6.0
EMBED_DEPTH = 1.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_WIDTH = 4.0
NUM_VENT_SLOTS = 5
VENT_ANGLE_SPACING = 30.0
CHAMFER_SIZE = 1.0

outer_radius = OUTER_DIAMETER / 2
wall_thickness = (OUTER_DIAMETER - INNER_DIAMETER) / 2
cutter_depth = wall_thickness + 0.2
cover = s3d.cylinder("Cover", OUTER_DIAMETER, COVER_HEIGHT)
cavity = s3d.cylinder("Inner cavity", INNER_DIAMETER, COVER_HEIGHT - 2 * wall_thickness)
cavity = s3d.at(cavity, z=wall_thickness)
s3d.cut(cover, cavity)
latch = s3d.extrude("Latch", s3d.rect(LATCH_WIDTH, LATCH_THICKNESS, chamfer=CHAMFER_SIZE), LATCH_HEIGHT)
latch = s3d.at(latch, z=COVER_HEIGHT - EMBED_DEPTH)
s3d.join(cover, latch)
slot = s3d.box("Vent cutter", cutter_depth, VENT_SLOT_WIDTH, VENT_SLOT_LENGTH)
slot = s3d.at(slot, on=s3d.ring(NUM_VENT_SLOTS, outer_radius - wall_thickness + cutter_depth / 2, angle=VENT_ANGLE_SPACING * (NUM_VENT_SLOTS - 1)), z=COVER_HEIGHT / 2)
s3d.cut(cover, slot)