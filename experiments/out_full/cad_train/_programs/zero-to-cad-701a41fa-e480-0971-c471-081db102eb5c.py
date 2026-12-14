import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
POCKET_DIAMETER = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 4.0
OUTER_CHAMFER = 2.0
MOUNTING_HOLE_DIAMETER = 6.0
MOUNTING_HOLE_OFFSET = 10.0
REINFORCEMENT_RIB_THICKNESS = 2.0
REINFORCEMENT_RIB_SPACING = 12.0

rib_outer_diameter = POCKET_DIAMETER + 2 * RIB_WIDTH
base = s3d.at(s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=OUTER_CHAMFER), PLATE_THICKNESS), z=REINFORCEMENT_RIB_THICKNESS)
s3d.hole(base, POCKET_DIAMETER, depth=PLATE_THICKNESS)
outer_rib = s3d.at(s3d.cylinder("outer_rib", rib_outer_diameter, RIB_HEIGHT), z=PLATE_THICKNESS + REINFORCEMENT_RIB_THICKNESS)
inner_cut = s3d.at(s3d.cylinder("inner_cut", POCKET_DIAMETER, RIB_HEIGHT), z=PLATE_THICKNESS + REINFORCEMENT_RIB_THICKNESS)
s3d.join(base, outer_rib)
s3d.cut(base, inner_cut)
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNTING_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNTING_HOLE_OFFSET))
vertical_ribs = s3d.at(s3d.extrude("vertical_reinforcement", s3d.rect(REINFORCEMENT_RIB_THICKNESS, PLATE_WIDTH - 2 * MOUNTING_HOLE_OFFSET), REINFORCEMENT_RIB_THICKNESS), z=0)
s3d.join(base, s3d.at(vertical_ribs, on=s3d.grid(5, 1, REINFORCEMENT_RIB_SPACING).move(x=6)))
horizontal_ribs = s3d.at(s3d.extrude("horizontal_reinforcement", s3d.rect(PLATE_LENGTH - 2 * MOUNTING_HOLE_OFFSET, REINFORCEMENT_RIB_THICKNESS), REINFORCEMENT_RIB_THICKNESS), z=0)
s3d.join(base, s3d.at(horizontal_ribs, on=s3d.grid(1, 3, 0, REINFORCEMENT_RIB_SPACING).move(y=4)) )