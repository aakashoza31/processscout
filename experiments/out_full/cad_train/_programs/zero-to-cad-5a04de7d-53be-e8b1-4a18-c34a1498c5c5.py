import sand3d as s3d

OVERALL_LENGTH = 80.0
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 3.0
THIN_SECTION_LENGTH = 30.0
THIN_SECTION_THICKNESS = 1.5
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 15.0
SLOT_OFFSET_FROM_END = 10.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
RIB_OUTWARD = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0

outer_radius = OUTER_DIAMETER / 2
body = s3d.cylinder("body", OUTER_DIAMETER, OVERALL_LENGTH - CHAMFER_DISTANCE)
top = s3d.at(s3d.cone("top chamfer", OUTER_DIAMETER, CHAMFER_DISTANCE, d2=OUTER_DIAMETER - 2 * CHAMFER_DISTANCE), z=OVERALL_LENGTH - CHAMFER_DISTANCE)
s3d.join(body, top)
s3d.cut(body, s3d.at(s3d.cylinder("inner cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, OVERALL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
thin_start = (OVERALL_LENGTH - THIN_SECTION_LENGTH) / 2
s3d.cut(body, s3d.at(s3d.cylinder("thin wall cavity", 2 * (outer_radius - THIN_SECTION_THICKNESS), THIN_SECTION_LENGTH), z=thin_start))
slot_depth = WALL_THICKNESS + 0.5
slot = s3d.at(s3d.box("side slot", slot_depth, SLOT_WIDTH, SLOT_HEIGHT), x=outer_radius - WALL_THICKNESS / 2 + slot_depth / 2, y=0, z=(OVERALL_LENGTH - SLOT_HEIGHT) / 2)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
rib = s3d.box("rib", WALL_THICKNESS, RIB_OUTWARD, RIB_WIDTH)
rib_y = outer_radius + RIB_OUTWARD / 2 - WALL_THICKNESS / 2
rib_1 = s3d.at(s3d.copy(rib), x=0, y=rib_y, z=SLOT_OFFSET_FROM_END + RIB_SPACING / 2 - RIB_WIDTH / 2)
rib_2 = s3d.at(s3d.copy(rib), x=0, y=rib_y, z=SLOT_OFFSET_FROM_END + RIB_SPACING * 1.5 - RIB_WIDTH / 2)
rib_3 = s3d.at(s3d.copy(rib), x=0, y=rib_y, z=SLOT_OFFSET_FROM_END + RIB_SPACING * 2.5 - RIB_WIDTH / 2)
rib_4 = s3d.at(rib, x=0, y=rib_y, z=SLOT_OFFSET_FROM_END + RIB_SPACING * 3.5 - RIB_WIDTH / 2)
s3d.join(body, rib_1, rib_2, rib_3, rib_4)