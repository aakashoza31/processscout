import sand3d as s3d

SPACER_WIDTH = 60.0
SPACER_DEPTH = 40.0
SPACER_THICKNESS = 8.0
APERTURE_RADIUS = 8.0
APERTURE_DEPTH = 6.0
FLANGE_WIDTH = 50.0
FLANGE_LENGTH = 30.0
FLANGE_THICKNESS = 4.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 8.0
RIB_THICKNESS = 2.0
CHAMFER = 0.5


def rib():
    return s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER), RIB_HEIGHT)


spacer = s3d.extrude("spacer", s3d.rect(SPACER_WIDTH, SPACER_DEPTH, chamfer=CHAMFER), SPACER_THICKNESS)
s3d.hole(spacer, 2 * APERTURE_RADIUS, depth=APERTURE_DEPTH)
flange = s3d.at(s3d.extrude("flange", s3d.rect(FLANGE_WIDTH, FLANGE_LENGTH, chamfer=CHAMFER), FLANGE_THICKNESS), z=SPACER_THICKNESS)
ribs = s3d.at(rib(), on=s3d.grid(6, 1, RIB_SPACING).move(x=-3), z=SPACER_THICKNESS + FLANGE_THICKNESS)
s3d.join(spacer, flange, ribs)