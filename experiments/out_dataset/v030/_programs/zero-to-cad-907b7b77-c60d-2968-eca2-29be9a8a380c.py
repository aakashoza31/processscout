import sand3d as s3d

R_BODY = 20
L_BODY = 80
R_SHOULDER = 30
L_SHOULDER = 15
GROOVE_WIDTH = 5
GROOVE_DEPTH = 4
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
HOLE_DIA = 6
HOLE_COUNTERBORE_DIA = 10
HOLE_COUNTERBORE_DEPTH = 4
HOLE_COUNTERBORE_ANGLE = 45
HOLE_SPACING = 30
RIB_THICKNESS = 2
RIB_HEIGHT = 5
RIB_COUNT = 4
RIB_SPACING = (L_BODY + L_SHOULDER - 2 * RIB_HEIGHT) / (RIB_COUNT + 1)

body = s3d.at(s3d.extrude("body", s3d.circle(2 * R_BODY), L_BODY), y=5)
shoulder = s3d.at(s3d.extrude("shoulder", s3d.circle(2 * R_SHOULDER), L_SHOULDER), y=5, z=L_BODY)
s3d.join(body, shoulder)
s3d.fillet(body, FILLET_RADIUS, edges="bottom")
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")

groove = s3d.at(s3d.box("longitudinal groove", GROOVE_WIDTH, GROOVE_DEPTH, L_BODY + L_SHOULDER), x=R_BODY - GROOVE_WIDTH / 2, y=3)
s3d.cut(body, groove)
s3d.hole(body, HOLE_COUNTERBORE_DIA, depth=L_BODY + L_SHOULDER, on=(0, 5))

def rib(z):
    return s3d.at(s3d.box("rib", RIB_THICKNESS, 2 * R_BODY, RIB_HEIGHT), y=-R_BODY + 5, z=z)

ribs = [rib(RIB_HEIGHT + (i + 1) * RIB_SPACING) for i in range(RIB_COUNT)]
s3d.join(body, ribs)