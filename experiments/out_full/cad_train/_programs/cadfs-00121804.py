import sand3d as s3d

RADIUS = 39
DEPTH = 5
CHAMFER_WIDTH = 4
VERTICAL_HEIGHT = DEPTH - CHAMFER_WIDTH
TOP_RADIUS = RADIUS - CHAMFER_WIDTH

body = s3d.extrude("ChamferedCylinder", s3d.circle(2 * RADIUS), VERTICAL_HEIGHT)
bevel = s3d.extrude("bevel", s3d.circle(2 * RADIUS), CHAMFER_WIDTH, taper=45, on=body.face("top"))
s3d.join(body, bevel)