import sand3d as s3d

PLATE_WIDTH = 250.0
PLATE_HEIGHT = 197.0
PLATE_THICKNESS = 4.0
CHAMFER_WIDTH = 4.0
HOLE_CENTER_Y = 83.5
HOLE_HALF_WIDTH = 15.0
HOLE_TOP_SAGITTA = 88.58 - HOLE_CENTER_Y
HOLE_BOTTOM_SAGITTA = HOLE_CENTER_Y - 78.48
MM = 0.001

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH * MM, PLATE_HEIGHT * MM), PLATE_THICKNESS * MM)
cutter = s3d.at(s3d.extrude("lens cutter", s3d.ellipse(2 * HOLE_HALF_WIDTH * MM, (HOLE_TOP_SAGITTA + HOLE_BOTTOM_SAGITTA) * MM), 8 * MM, both=True), y=(HOLE_CENTER_Y - 2.0) * MM)
s3d.cut(plate, cutter)
