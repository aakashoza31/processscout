import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 20.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 12.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 3.0
TAB_WIDTH = RAIL_WIDTH * 0.3
TAB_HEIGHT = 4.0
HALF_W = RAIL_WIDTH / 2.0
HALF_H = RAIL_HEIGHT / 2.0
TAB_HALF = TAB_WIDTH / 2.0

outer_profile = s3d.poly([
    (-HALF_W + CHAMFER_SIZE, -HALF_H),
    (HALF_W - CHAMFER_SIZE, -HALF_H),
    (HALF_W, -HALF_H + CHAMFER_SIZE),
    (HALF_W, HALF_H - CHAMFER_SIZE),
    (HALF_W - CHAMFER_SIZE, HALF_H),
    (TAB_HALF + CHAMFER_SIZE, HALF_H),
    (TAB_HALF, HALF_H + CHAMFER_SIZE),
    (TAB_HALF, HALF_H + TAB_HEIGHT - CHAMFER_SIZE),
    (TAB_HALF - CHAMFER_SIZE, HALF_H + TAB_HEIGHT),
    (-TAB_HALF + CHAMFER_SIZE, HALF_H + TAB_HEIGHT),
    (-TAB_HALF, HALF_H + TAB_HEIGHT - CHAMFER_SIZE),
    (-TAB_HALF, HALF_H + CHAMFER_SIZE),
    (-TAB_HALF - CHAMFER_SIZE, HALF_H),
    (-HALF_W + CHAMFER_SIZE, HALF_H),
    (-HALF_W, HALF_H - CHAMFER_SIZE),
    (-HALF_W, -HALF_H + CHAMFER_SIZE),
])
inner_half_w = HALF_W - WALL_THICKNESS
inner_half_h = HALF_H - WALL_THICKNESS
inner_tab_half = TAB_HALF - WALL_THICKNESS
inner_profile = s3d.poly([
    (-inner_half_w, -inner_half_h),
    (inner_half_w, -inner_half_h),
    (inner_half_w, inner_half_h),
    (inner_tab_half, inner_half_h),
    (inner_tab_half, HALF_H + TAB_HEIGHT - WALL_THICKNESS),
    (-inner_tab_half, HALF_H + TAB_HEIGHT - WALL_THICKNESS),
    (-inner_tab_half, inner_half_h),
    (-inner_half_w, inner_half_h),
])

rail = s3d.at(s3d.extrude("Rail", outer_profile, RAIL_LENGTH), z=RIB_DEPTH)
cavity = s3d.at(s3d.extrude("Cavity", inner_profile, RAIL_LENGTH - 2 * WALL_THICKNESS), z=RIB_DEPTH + WALL_THICKNESS)
s3d.cut(rail, cavity)
slot_cutter_depth = RAIL_WIDTH + TAB_HEIGHT + WALL_THICKNESS
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, slot_cutter_depth, SLOT_HEIGHT), y=HALF_H + TAB_HEIGHT - slot_cutter_depth / 2, z=RIB_DEPTH + RAIL_LENGTH / 2)
s3d.cut(rail, slot)
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH)
s3d.join(rail, rib)
s3d.hole(rail, HOLE_DIAMETER, depth=RAIL_LENGTH + 2 * WALL_THICKNESS, on=s3d.grid(2, 1, HOLE_SPACING).move(z=RIB_DEPTH + RAIL_LENGTH))