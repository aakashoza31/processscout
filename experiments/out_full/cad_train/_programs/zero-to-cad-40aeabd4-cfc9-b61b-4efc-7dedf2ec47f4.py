import sand3d as s3d

OUTER_DIA = 70.0
INNER_DIA = 30.0
LENGTH = 60.0
SHOULDER_LEN = 15.0
FILLET_R = 3.0
HOLE_DIA = 5.0
HOLE_COUNT = 8

OUTER_R = OUTER_DIA / 2
INNER_R = INNER_DIA / 2
SHOULDER_R = INNER_R + FILLET_R
WALL_THICKNESS = OUTER_R - SHOULDER_R
MAIN_HEIGHT = LENGTH - SHOULDER_LEN

body = s3d.revolve("ParametricBody", [
    (INNER_R, 0),
    (OUTER_R - FILLET_R, 0),
    s3d.arc(center=(OUTER_R - FILLET_R, FILLET_R), r=FILLET_R, start=-90, end=0),
    (OUTER_R, MAIN_HEIGHT - FILLET_R),
    s3d.arc(center=(OUTER_R - FILLET_R, MAIN_HEIGHT - FILLET_R), r=FILLET_R, start=0, end=90),
    (SHOULDER_R + FILLET_R, MAIN_HEIGHT),
    s3d.arc(center=(SHOULDER_R + FILLET_R, MAIN_HEIGHT + FILLET_R), r=FILLET_R, start=-90, end=-180),
    (SHOULDER_R, LENGTH - FILLET_R),
    s3d.arc(center=(SHOULDER_R - FILLET_R, LENGTH - FILLET_R), r=FILLET_R, start=0, end=90),
    (INNER_R, LENGTH),
])
s3d.hole(body, HOLE_DIA, depth=OUTER_DIA * 2, on=s3d.ring(HOLE_COUNT, SHOULDER_R + WALL_THICKNESS / 2).turn(ry=90))
