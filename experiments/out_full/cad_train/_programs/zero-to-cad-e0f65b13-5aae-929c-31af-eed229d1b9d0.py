import sand3d as s3d

FLANGE_WIDTH = 60.0
FLANGE_DEPTH = 60.0
FLANGE_THICKNESS = 8.0
TUBE_DIAMETER = 20.0
LOFT_HEIGHT = 20.0
SQUARE_WIDTH = FLANGE_WIDTH * 0.6
SQUARE_DEPTH = FLANGE_DEPTH * 0.6

loft = s3d.loft("loft",
    s3d.at(s3d.rect(SQUARE_WIDTH, SQUARE_DEPTH), on=s3d.Frame((0, 0, 0))),
    s3d.at(s3d.circle(TUBE_DIAMETER), on=s3d.Frame((0, 0, LOFT_HEIGHT))),
)
