import sand3d as s3d

CAP_OUTER_DIAMETER = 80
CAP_HEIGHT = 30
WALL_THICKNESS = 5
RIB_HEIGHT = 8
RIB_WIDTH_CIRCUM = 4
RIB_THICKNESS_RADIAL = 2
RIB_COUNT = 12
VENT_SLOT_WIDTH = 8
VENT_SLOT_HEIGHT = 12
VENT_SLOT_DEPTH = 3
VENT_SLOT_COUNT = 8
CHAMFER_SIZE = 1

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
outer_straight_height = CAP_HEIGHT - CHAMFER_SIZE
inner_straight_height = CAP_HEIGHT - 2 * CHAMFER_SIZE

base = s3d.cylinder("Cap", CAP_OUTER_DIAMETER, outer_straight_height)
outer_bevel = s3d.at(s3d.cone("Outer chamfer", CAP_OUTER_DIAMETER, CHAMFER_SIZE, d2=CAP_OUTER_DIAMETER - 2 * CHAMFER_SIZE), z=outer_straight_height)
s3d.join(base, outer_bevel)

inner_cutter = s3d.at(s3d.cylinder("Interior cutter", inner_radius * 2, inner_straight_height + 1), z=-1)
inner_bevel = s3d.at(s3d.cone("Interior chamfer", inner_radius * 2, CHAMFER_SIZE, d2=inner_radius * 2 - 2 * CHAMFER_SIZE), z=CAP_HEIGHT - 2 * CHAMFER_SIZE)
s3d.join(inner_cutter, inner_bevel)
s3d.cut(base, inner_cutter)

rib = s3d.box("Rib", RIB_WIDTH_CIRCUM, RIB_HEIGHT, RIB_THICKNESS_RADIAL)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, outer_radius + RIB_THICKNESS_RADIAL / 2), z=CAP_HEIGHT - RIB_HEIGHT / 2 + RIB_THICKNESS_RADIAL / 2 - RIB_THICKNESS_RADIAL / 2)
s3d.join(base, ribs)

slot = s3d.box("Vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_DEPTH, CAP_HEIGHT)
slots = s3d.at(slot, on=s3d.ring(VENT_SLOT_COUNT, 0), z=CAP_HEIGHT / 2)
s3d.cut(base, slots)