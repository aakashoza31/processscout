import sand3d as s3d
import math

OUTER_FLAT = 60
BAR_LEN = 100
WALL = 5
CHAM = 3
HOLE_DIA = 8
RIB_H = 4
RIB_W = 6
POCKET_DEPTH = 10
OUTER_RADIUS = OUTER_FLAT / math.sqrt(3)
INNER_RADIUS = OUTER_RADIUS - WALL
OUTER_VERTEX_RADIUS = OUTER_RADIUS / 2
INNER_VERTEX_RADIUS = INNER_RADIUS / 2
RIB_DEPTH = WALL

body = s3d.extrude("Hexagonal_bar", s3d.polygon(6, OUTER_RADIUS), BAR_LEN)
inner = s3d.extrude("Inner_cutter", s3d.poly([(INNER_VERTEX_RADIUS, 0), (INNER_VERTEX_RADIUS / 2, INNER_VERTEX_RADIUS * math.sqrt(3) / 2), (-INNER_VERTEX_RADIUS / 2, INNER_VERTEX_RADIUS * math.sqrt(3) / 2), (-INNER_VERTEX_RADIUS, 0), (-INNER_VERTEX_RADIUS / 2, -INNER_VERTEX_RADIUS * math.sqrt(3) / 2), (INNER_VERTEX_RADIUS / 2, -INNER_VERTEX_RADIUS * math.sqrt(3) / 2)], chamfer=CHAM), BAR_LEN)
s3d.cut(body, inner)

def side_rib(x, y, angle):
    return s3d.at(s3d.box("Side_rib", RIB_W, RIB_DEPTH, RIB_H), x=x, y=y, z=BAR_LEN / 2, rz=angle)

rib_x = side_rib(OUTER_VERTEX_RADIUS * 0.875, OUTER_VERTEX_RADIUS * 0.5, 120)
rib_xn = side_rib(-OUTER_VERTEX_RADIUS * 0.875, -OUTER_VERTEX_RADIUS * 0.5, -60)
rib_y = side_rib(0, OUTER_VERTEX_RADIUS * math.sqrt(3) / 2 + RIB_DEPTH / 2, 0)
rib_yn = side_rib(0, -OUTER_VERTEX_RADIUS * math.sqrt(3) / 2 - RIB_DEPTH / 2, 0)
s3d.join(body, rib_x, rib_xn, rib_y, rib_yn)