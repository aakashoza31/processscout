import sand3d as s3d

OVERALL_WIDTH = 70.0
OVERALL_HEIGHT = 45.0
OVERALL_THICKNESS = 6.0
WEB_HEIGHT = 30.0
FLANGE_THICKNESS = 6.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0
CENTRAL_HOLE_DIA = 10.0
CENTRAL_HOLE_DEPTH = 3.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8

profile_height = FLANGE_THICKNESS + WEB_HEIGHT
hole_x = OVERALL_WIDTH / 2
hole_y = FLANGE_THICKNESS + WEB_HEIGHT / 2 - profile_height / 2
counterbore_dia = CENTRAL_HOLE_DIA * 1.5

spacer = s3d.extrude("spacer", s3d.rect(OVERALL_WIDTH, profile_height, r=FILLET_RADIUS), OVERALL_THICKNESS)
s3d.pocket(spacer, s3d.rect(RIB_THICKNESS, RIB_HEIGHT), depth=OVERALL_THICKNESS, on=s3d.grid(2, 1, RIB_SPACING).move(y=hole_y))
s3d.hole(spacer, CENTRAL_HOLE_DIA, on=(hole_x, hole_y), depth=OVERALL_THICKNESS, cbore=(counterbore_dia, CENTRAL_HOLE_DEPTH))
s3d.chamfer(spacer, CHAMFER_DISTANCE, edges="top")