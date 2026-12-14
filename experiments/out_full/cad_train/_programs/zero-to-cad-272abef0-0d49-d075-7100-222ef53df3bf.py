import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
LEG_THICKNESS = 8.0
LOFT_HEIGHT = 50.0
STEP_HEIGHT = 5.0
WIDTH_INCREMENT = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
LIP_THICKNESS = 2.0
LIP_HEIGHT = 5.0
CHAMFER_SIZE = 0.8

def tier(z, depth):
    return s3d.at(s3d.extrude("Tapered tier", s3d.rect(LEG_WIDTH, depth), STEP_HEIGHT), z=z)

body = s3d.extrude("TaperedPart", s3d.rect(LEG_WIDTH, LEG_THICKNESS), LEG_THICKNESS)
body = s3d.join(body, tier(LEG_THICKNESS, LEG_THICKNESS + WIDTH_INCREMENT))
body = s3d.join(body, tier(LEG_THICKNESS + STEP_HEIGHT, LEG_THICKNESS + 2 * WIDTH_INCREMENT))
body = s3d.join(body, tier(LEG_THICKNESS + 2 * STEP_HEIGHT, LEG_THICKNESS + 3 * WIDTH_INCREMENT))
body = s3d.join(body, tier(LEG_THICKNESS + 3 * STEP_HEIGHT, LEG_THICKNESS + 4 * WIDTH_INCREMENT))
body = s3d.join(body, tier(LEG_THICKNESS + 4 * STEP_HEIGHT, LEG_THICKNESS + 5 * WIDTH_INCREMENT))
body = s3d.join(body, tier(LEG_THICKNESS + 5 * STEP_HEIGHT, LEG_THICKNESS + 6 * WIDTH_INCREMENT))
body = s3d.join(body, tier(LEG_THICKNESS + 6 * STEP_HEIGHT, LEG_THICKNESS + 7 * WIDTH_INCREMENT))
body = s3d.join(body, tier(LEG_THICKNESS + 7 * STEP_HEIGHT, LEG_THICKNESS + 8 * WIDTH_INCREMENT))
body = s3d.join(body, tier(LEG_THICKNESS + 8 * STEP_HEIGHT, LEG_THICKNESS + 9 * WIDTH_INCREMENT))
body = s3d.join(body, tier(LEG_THICKNESS + 9 * STEP_HEIGHT, LEG_THICKNESS + 10 * WIDTH_INCREMENT))
lip_width = LEG_WIDTH + 2 * LIP_THICKNESS
lip_depth = LEG_THICKNESS + 10 * WIDTH_INCREMENT + 2 * LIP_THICKNESS
lip = s3d.at(s3d.extrude("Lip", s3d.rect(lip_width, lip_depth), LIP_HEIGHT), z=LEG_THICKNESS + LOFT_HEIGHT)
body = s3d.join(body, lip)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, LEG_WIDTH - 10, HOLE_SPACING))