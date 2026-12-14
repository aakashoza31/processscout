import sand3d as s3d

BASE_LENGTH = 139.7
BASE_HEIGHT = 50.8
RIDGE_HEIGHT = 150.01
RIGHT_TOP_HEIGHT = 51.22
TOP_INSET = 0.4064
BEVEL_OFFSET = 0.287
RIDGE_X = -40.92
BEVEL_X = -40.63
EXTRUSION_DEPTH = 254.0
EXTRUSION_OFFSET = 25.4
RECESS_WIDTH = 152.4
RECESS_HEIGHT = 57.15
RECESS_DEPTH = 0.5

slope_length = ((RIDGE_X + BASE_LENGTH) ** 2 + (RIDGE_HEIGHT - RIGHT_TOP_HEIGHT) ** 2) ** 0.5
body = s3d.extrude("Extruded profile", s3d.poly([
    (0, 0), (-BASE_LENGTH, 0), (-BASE_LENGTH, RIGHT_TOP_HEIGHT),
    (RIDGE_X, RIDGE_HEIGHT), (BEVEL_X, RIDGE_HEIGHT - BEVEL_OFFSET),
    (-BASE_LENGTH + TOP_INSET, BASE_HEIGHT + TOP_INSET),
    (-BASE_LENGTH + TOP_INSET, BASE_HEIGHT), (0, BASE_HEIGHT),
]), EXTRUSION_DEPTH)
body = s3d.transform(body, x=BASE_LENGTH / 2, z=EXTRUSION_DEPTH / 2)
face = s3d.Frame(
    origin=(-BASE_LENGTH / 2, RIGHT_TOP_HEIGHT, EXTRUSION_DEPTH / 2),
    normal=(-(RIDGE_HEIGHT - RIGHT_TOP_HEIGHT) / slope_length, (RIDGE_X + BASE_LENGTH) / slope_length, 0),
    up=(0, 0, 1),
)
tool = s3d.extrude("recess tool", s3d.rect(RECESS_WIDTH, RECESS_HEIGHT), RECESS_DEPTH, both=True)
tool = s3d.at(tool, on=face.offset(RECESS_DEPTH / 2))
s3d.cut(body, tool)