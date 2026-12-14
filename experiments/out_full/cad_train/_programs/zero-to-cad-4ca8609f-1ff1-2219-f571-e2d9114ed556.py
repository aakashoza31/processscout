import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 6.0
BASE_CHAMFER = 0.5
L_OUTER_WIDTH = 70.0
L_OUTER_DEPTH = 50.0
L_HEIGHT = 12.0
L_INNER_WIDTH = 50.0
L_INNER_DEPTH = 30.0
TAP_DIAMETER = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0

part = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=BASE_CHAMFER), BASE_THICKNESS)
wall = s3d.extrude("walls", s3d.poly([(-L_OUTER_WIDTH/2, -L_OUTER_DEPTH/2), (L_OUTER_WIDTH/2, -L_OUTER_DEPTH/2), (L_OUTER_WIDTH/2, -5), (-10, -5), (-10, L_OUTER_DEPTH/2), (-L_OUTER_WIDTH/2, L_OUTER_DEPTH/2)]), L_HEIGHT)
wall = s3d.at(wall, z=BASE_THICKNESS)
s3d.join(part, wall)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(4, 3, RIB_SPACING, RIB_SPACING))
s3d.join(part, ribs)
s3d.hole(part, TAP_DIAMETER, on=[(-25, -15), (-25, 0), (0, -15), (10, -15), (10, 10)])