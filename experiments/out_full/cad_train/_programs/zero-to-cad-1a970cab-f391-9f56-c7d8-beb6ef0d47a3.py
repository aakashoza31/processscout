import sand3d as s3d

HEX_RADIUS = 40.0
THICKNESS = 10.0
CHAMFER_DIST = 2.0
HOLE_DIA = 6.0
CSK_DIA = 10.0
CSK_ANGLE = 82.0
INNER_RECT_WIDTH = 20.0
INNER_RECT_HEIGHT = 10.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 6.0
HOLE_OFFSET = 5.0

base = s3d.extrude("Base", s3d.polygon(6, HEX_RADIUS), THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
opening = s3d.extrude("Opening cutter", s3d.rect(INNER_RECT_WIDTH, INNER_RECT_HEIGHT, chamfer=CHAMFER_DIST), THICKNESS + 2)
s3d.at(opening, z=-1)
s3d.cut(base, opening)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH)
s3d.at(rib, z=-RIB_DEPTH)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIA)