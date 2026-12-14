import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
PULLEY_THICKNESS = 10.0
GROOVE_DEPTH = 3.0
GROOVE_WIDTH_NARROW = 4.0
GROOVE_WIDTH_WIDE = 6.0
GROOVE_SPACING = 2.0
SET_SCREW_SLOT_WIDTH = 3.0
SET_SCREW_SLOT_LENGTH = 6.0
SET_SCREW_DEPTH = 5.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 1.5
RIB_HEIGHT = 3.0
RIB_COUNT = 4

body = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_THICKNESS)
s3d.hole(body, INNER_DIAMETER)
narrow_start = OUTER_DIAMETER / 2 - GROOVE_DEPTH
narrow_groove = s3d.revolve("Narrow groove", [(narrow_start, 0), (OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, GROOVE_WIDTH_NARROW / 2), (narrow_start, GROOVE_WIDTH_NARROW / 2)])
wide_start = OUTER_DIAMETER / 2 - (2 * GROOVE_DEPTH + GROOVE_SPACING)
wide_groove = s3d.revolve("Wide groove", [(wide_start, 0), (wide_start + GROOVE_DEPTH, 0), (wide_start + GROOVE_DEPTH, GROOVE_WIDTH_WIDE / 2), (wide_start, GROOVE_WIDTH_WIDE / 2)])
s3d.cut(body, narrow_groove, wide_groove)
slot_radius = INNER_DIAMETER / 2 + SET_SCREW_SLOT_LENGTH / 2
slot = s3d.extrude("Set screw slot", s3d.rect(SET_SCREW_SLOT_LENGTH, SET_SCREW_SLOT_WIDTH), SET_SCREW_DEPTH + 2)
slots = s3d.at(slot, on=s3d.ring(4, slot_radius), z=PULLEY_THICKNESS-SET_SCREW_DEPTH)
s3d.cut(body, slots)
rib_radius = INNER_DIAMETER / 2 + RIB_THICKNESS / 2
rib = s3d.box("Hub rib", RIB_THICKNESS, RIB_HEIGHT, PULLEY_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_radius))
s3d.join(body, ribs)
