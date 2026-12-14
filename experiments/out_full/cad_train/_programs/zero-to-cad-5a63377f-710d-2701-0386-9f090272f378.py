import sand3d as s3d

BODY_WIDTH = 60.0
BODY_DEPTH = 50.0
BODY_HEIGHT = 30.0
BODY_WALL = 4.0
BODY_CHAMFER = 2.0
CAVITY_WIDTH = 52.0
CAVITY_DEPTH = 42.0
CAVITY_HEIGHT = 25.0
CAVITY_TAPER = 5.0
HOLES_DIAMETER = 5.0
HOLES_TAP_DIA = 4.5
HOLES_ROWS = 3
HOLES_COLS = 2
HOLES_SPACING_X = 15.0
HOLES_SPACING_Y = 12.0
HOLES_OFFSET_X = -7.5
HOLES_OFFSET_Y = -12.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_OFFSET_Z = 5.0

body = s3d.box("XMountSocket", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
cavity_profile = s3d.poly([
    (-CAVITY_WIDTH / 2, -CAVITY_DEPTH / 2),
    (CAVITY_WIDTH / 2, -CAVITY_DEPTH / 2),
    (CAVITY_WIDTH / 2, CAVITY_DEPTH / 2 - CAVITY_TAPER),
    (CAVITY_WIDTH / 2 - CAVITY_TAPER, CAVITY_DEPTH / 2),
    (-CAVITY_WIDTH / 2, CAVITY_DEPTH / 2),
])
cavity = s3d.extrude("cavity", cavity_profile, CAVITY_HEIGHT)
s3d.cut(body, cavity)
entrance = s3d.extrude("entrance relief", s3d.rect(BODY_WIDTH, BODY_CHAMFER), BODY_CHAMFER)
s3d.cut(body, s3d.at(entrance, y=-BODY_DEPTH / 2 + BODY_CHAMFER / 2))
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, x=-RIB_WIDTH / 2, y=-RIB_HEIGHT / 2, z=BODY_HEIGHT - RIB_OFFSET_Z - RIB_THICKNESS / 2)
rib2 = s3d.at(s3d.copy(rib), x=RIB_WIDTH / 2, y=-RIB_HEIGHT / 2, z=BODY_HEIGHT - RIB_OFFSET_Z - RIB_THICKNESS / 2)
s3d.join(body, ribs, rib2)
rear = s3d.Frame((0, BODY_DEPTH / 2, BODY_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(HOLES_COLS, HOLES_ROWS, HOLES_SPACING_X, HOLES_SPACING_Y, on=rear).move(x=HOLES_OFFSET_X, z=HOLES_OFFSET_Y)
s3d.hole(body, HOLES_DIAMETER, depth=BODY_WALL * 2, on=hole_frames)