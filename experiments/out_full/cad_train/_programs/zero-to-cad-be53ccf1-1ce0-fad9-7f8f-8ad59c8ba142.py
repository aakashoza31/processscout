import sand3d as s3d

BODY_LENGTH = 80.0
BODY_WIDTH = 50.0
BODY_THICK = 5.0
FLANGE_THICK = 2.0
FLANGE_HEIGHT = 6.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
HOLE_DIA = 6.0
CBORE_DIA = 10.0
CBORE_DEPTH = 2.0
FILLET_RADIUS = 0.8
RIB_THICK = 3.0
RIB_OFFSET = 10.0

overlap = min(BODY_THICK, FLANGE_HEIGHT) * 0.001
body = s3d.box("Bracket", BODY_LENGTH, BODY_WIDTH, BODY_THICK)
rib_height = FLANGE_HEIGHT + overlap
rib_length = BODY_WIDTH - 2 * FLANGE_THICK
rib = s3d.at(s3d.box("Rib", RIB_THICK, rib_length, rib_height), x=-BODY_LENGTH / 2 + RIB_OFFSET, z=BODY_THICK)
s3d.join(body, rib)
rib = s3d.at(s3d.box("Rib", RIB_THICK, rib_length, rib_height), x=BODY_LENGTH / 2 - RIB_OFFSET, z=BODY_THICK)
s3d.join(body, rib)
flange_bottom = BODY_THICK + FLANGE_HEIGHT - overlap
flange = s3d.at(s3d.box("Flange", BODY_LENGTH + 2 * FLANGE_THICK, BODY_WIDTH + 2 * FLANGE_THICK, FLANGE_HEIGHT), z=flange_bottom)
s3d.join(body, flange)
s3d.hole(body, HOLE_DIA, depth=None, cbore=(CBORE_DIA, CBORE_DEPTH), on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.fillet(body, FILLET_RADIUS, edges="bottom")