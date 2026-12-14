import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 40.0
CLAMP_THICKNESS = 10.0
WALL_THICKNESS = 3.0
CENTRAL_HOLE_DIA = 12.0
SPLIT_GAP_WIDTH = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 1.0
MOUNTING_HOLE_DIA = 6.0
MOUNTING_HOLE_OFFSET = 10.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_SPACING = 12.0
RIB_LENGTH = CLAMP_WIDTH - 2 * WALL_THICKNESS

base = s3d.extrude("Clamp", s3d.rect(CLAMP_LENGTH, CLAMP_WIDTH, chamfer=CHAMFER_DISTANCE), CLAMP_THICKNESS)
s3d.hole(base, CENTRAL_HOLE_DIA)
s3d.hole(base, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, CLAMP_LENGTH - 2 * MOUNTING_HOLE_OFFSET))
gap = s3d.box("Split gap", SPLIT_GAP_WIDTH, CLAMP_WIDTH - 2 * WALL_THICKNESS, CLAMP_THICKNESS + 2 * WALL_THICKNESS)
s3d.cut(base, s3d.at(gap, z=-WALL_THICKNESS))
rib_count = int((CLAMP_LENGTH - 2 * MOUNTING_HOLE_OFFSET) / RIB_SPACING) + 1
ribs = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING, on=s3d.Frame((-CLAMP_LENGTH / 2 + MOUNTING_HOLE_OFFSET + (rib_count - 1) * RIB_SPACING / 2, 0, CLAMP_THICKNESS / 2))))
s3d.join(base, ribs)
pocket_width = (CLAMP_WIDTH - SPLIT_GAP_WIDTH) / 2 - WALL_THICKNESS
pocket_depth = CLAMP_THICKNESS - WALL_THICKNESS
pocket_y_offset = SPLIT_GAP_WIDTH / 2 + pocket_width / 2
pockets = s3d.at(s3d.box("Clearance pocket", pocket_width, CLAMP_LENGTH - 2 * WALL_THICKNESS, pocket_depth), on=s3d.grid(1, 2, 0, CLAMP_WIDTH - SPLIT_GAP_WIDTH))
s3d.cut(base, s3d.at(pockets, z=0))