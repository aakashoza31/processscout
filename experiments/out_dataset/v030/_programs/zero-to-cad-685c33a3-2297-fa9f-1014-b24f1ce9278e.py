import sand3d as s3d

LENGTH = 100.0
WEB_HEIGHT = 40.0
FLANGE_WIDTH = 30.0
WEB_THICKNESS = 6.0
FLANGE_THICKNESS = 10.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 8.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 5.0
HOLE_ROWS = 2
HOLE_COLS = 4
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_EDGE_MARGIN = 5.0
CHAMFER_DIST = 0.5

rib_height = WEB_HEIGHT - 2 * RIB_OFFSET
profile = s3d.poly([
    (-FLANGE_WIDTH / 2, -WEB_HEIGHT / 2 + 2),
    (FLANGE_WIDTH / 2, -WEB_HEIGHT / 2 + 2),
    (FLANGE_WIDTH / 2 - WEB_THICKNESS, -WEB_HEIGHT / 2 + FLANGE_THICKNESS + 2),
    (-FLANGE_WIDTH / 2 + WEB_THICKNESS, -WEB_HEIGHT / 2 + FLANGE_THICKNESS + 2),
    (-FLANGE_WIDTH / 2 + WEB_THICKNESS, WEB_HEIGHT / 2 - FLANGE_THICKNESS + 2),
    (FLANGE_WIDTH / 2 - WEB_THICKNESS, WEB_HEIGHT / 2 - FLANGE_THICKNESS + 2),
    (FLANGE_WIDTH / 2, WEB_HEIGHT / 2 + 2),
    (-FLANGE_WIDTH / 2, WEB_HEIGHT / 2 + 2),
])
base = s3d.at(s3d.extrude("Part", profile, LENGTH), z=4)
s3d.chamfer(base, CHAMFER_DIST)
rib = s3d.box("rib", RIB_THICKNESS, RIB_THICKNESS, rib_height)
ribs = [
    s3d.at(s3d.copy(rib), y=-WEB_HEIGHT / 2, z=0),
    s3d.at(s3d.copy(rib), y=-WEB_HEIGHT / 2, z=20),
    s3d.at(s3d.copy(rib), y=-WEB_HEIGHT / 2, z=40),
    s3d.at(s3d.copy(rib), y=-WEB_HEIGHT / 2, z=60),
    s3d.at(rib, y=-WEB_HEIGHT / 2, z=80),
]
s3d.join(base, ribs)
hole_frame = s3d.Frame((0, WEB_HEIGHT / 2 + 2, LENGTH / 2 + 4), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=hole_frame))