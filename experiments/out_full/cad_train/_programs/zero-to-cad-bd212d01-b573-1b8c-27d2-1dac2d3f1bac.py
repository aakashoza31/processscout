import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 5.0
EXTRUSION_HEIGHT = 20.0
TAPER_ANGLE = 5.0
BOLT_DIA = 4.0
CBORE_DIA = 7.0
CBORE_DEPTH = 3.0
FILLET_RADIUS = 0.3
CHAMFER = 0.5
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_THICKNESS)
upright = s3d.extrude("Tapered extrusion", s3d.rect(BASE_THICKNESS, BASE_DEPTH), EXTRUSION_HEIGHT, taper=TAPER_ANGLE)
upright = s3d.at(upright, x=BASE_WIDTH / 2 - BASE_THICKNESS / 2)
s3d.join(base, upright)
s3d.hole(base, BOLT_DIA, on=(BASE_WIDTH / 2 - BASE_THICKNESS / 2, 0), cbore=(CBORE_DIA, CBORE_DEPTH))