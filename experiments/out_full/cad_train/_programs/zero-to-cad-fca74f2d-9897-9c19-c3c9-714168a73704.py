import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
RIDGE_WIDTH = 12.0
RIDGE_HEIGHT = 2.0
RIDGE_NOTCH_DIA = 6.0
LUG_LENGTH = 20.0
LUG_WIDTH = 12.0
LUG_THICKNESS = PLATE_THICKNESS
LUG_HOLE_DIA = 4.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 2.0
CHAMFER_SIZE = 1.0
RIDGE_FILLET = 0.5
base = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
ridge = s3d.box("ridge", RIDGE_WIDTH, PLATE_WIDTH, RIDGE_HEIGHT)
ridge = s3d.at(ridge, z=PLATE_THICKNESS)
s3d.hole(ridge, RIDGE_NOTCH_DIA)
s3d.soften(ridge, RIDGE_FILLET)
s3d.join(base, ridge)
lugs = s3d.at(s3d.box("lug", LUG_LENGTH, LUG_WIDTH, LUG_THICKNESS), on=s3d.grid(2, 2, PLATE_LENGTH - LUG_LENGTH, PLATE_WIDTH - LUG_WIDTH), z=PLATE_THICKNESS / 2)
s3d.join(base, lugs)
rib = s3d.box("rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, LUG_HOLE_DIA, depth=PLATE_THICKNESS + 2, on=base.face("bottom").offset(PLATE_THICKNESS / 2))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")