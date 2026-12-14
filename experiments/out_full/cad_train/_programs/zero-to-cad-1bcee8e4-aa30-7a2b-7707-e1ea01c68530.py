import sand3d as s3d

OUTER_RADIUS = 30.0
OUTER_HEIGHT = 10.0
INNER_HEX_RADIUS = 20.0
INNER_DEPTH = 4.0
THROUGH_HOLE_DIA = 5.0
SET_SCREW_DIA = 3.0
SET_SCREW_OFFSET = 12.0
CHAMFER = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
COUNTERBORE_DEPTH = 2.0
RIB_RADIUS = OUTER_RADIUS - RIB_WIDTH / 2 + 0.86

base = s3d.extrude("HexagonalBase", s3d.polygon(6, 2 * OUTER_RADIUS), OUTER_HEIGHT)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), OUTER_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(6, RIB_RADIUS))
s3d.join(base, ribs)
s3d.pocket(base, s3d.polygon(6, 2 * INNER_HEX_RADIUS), depth=INNER_DEPTH)
s3d.hole(base, THROUGH_HOLE_DIA)
s3d.hole(base, SET_SCREW_DIA, on=(SET_SCREW_OFFSET, 0))
s3d.hole(base, THROUGH_HOLE_DIA, cbore=(THROUGH_HOLE_DIA, COUNTERBORE_DEPTH), on=(SET_SCREW_OFFSET, 0))
s3d.chamfer(base, CHAMFER, edges="top")