import sand3d as s3d

CAP_OUTER_DIAMETER = 60
CAP_HEIGHT = 20
WALL_THICKNESS = 4
FLANGE_WIDTH = 12
FLANGE_THICKNESS = 5
RIDGE_HEIGHT = 2
RIDGE_WIDTH = 4
SLOT_WIDTH = 5
SLOT_LENGTH = 30
SLOT_DEPTH = WALL_THICKNESS - 0.5
CHAMFER_SIZE = 0.5

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS

cap = s3d.extrude("cap wall", s3d.circle(CAP_OUTER_DIAMETER), CAP_HEIGHT)
s3d.hole(cap, inner_radius * 2, depth=CAP_HEIGHT)
flange = s3d.extrude("flange", s3d.circle(CAP_OUTER_DIAMETER + 2 * FLANGE_WIDTH), FLANGE_THICKNESS)
s3d.join(cap, flange)
ridge = s3d.at(s3d.cylinder("ridge", inner_radius * 2 + 2 * RIDGE_WIDTH, RIDGE_HEIGHT), z=CAP_HEIGHT - RIDGE_HEIGHT)
s3d.join(cap, ridge)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH + WALL_THICKNESS), x=outer_radius - SLOT_DEPTH / 2, z=CAP_HEIGHT / 2)
s3d.cut(cap, slot)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top")