import sand3d as s3d

WEB_HEIGHT = 80.391
BOTTOM_Y = -35.87
TOP_Y = 44.52
WEB_THICKNESS = 3.175
BOTTOM_FLANGE_WIDTH = 34.925
TOP_FLANGE_END = 53.975
TOP_FLANGE_BOTTOM = 41.34
BOTTOM_FLANGE_TOP = -32.7
LENGTH = 203.2
HOLE_RADIUS = 3.175
HOLE_PITCH = 25.4
HOLE_COUNT = 8
HOLE_FIRST_Z = 12.7
NOTCH_START_Z = 133.35
NOTCH_END_Z = 184.15
NOTCH_START_X = 15.875
NOTCH_END_X = 53.975
CUT_DEPTH = 101.6
NOTCH_LENGTH = 25.4

x_center = TOP_FLANGE_END / 2
y_center = (BOTTOM_Y + TOP_Y) / 2
profile = [
    (-x_center, TOP_Y - y_center),
    (-x_center, BOTTOM_Y - y_center),
    (BOTTOM_FLANGE_WIDTH - x_center, BOTTOM_Y - y_center),
    (BOTTOM_FLANGE_WIDTH - x_center, BOTTOM_FLANGE_TOP - y_center),
    (WEB_THICKNESS - x_center, BOTTOM_FLANGE_TOP - y_center),
    (WEB_THICKNESS - x_center, TOP_FLANGE_BOTTOM - y_center),
    (TOP_FLANGE_END - x_center, TOP_FLANGE_BOTTOM - y_center),
    (TOP_FLANGE_END - x_center, TOP_Y - y_center),
]
body = s3d.extrude("angle_body", profile, LENGTH)
hole_frames = s3d.grid(
    2, HOLE_COUNT, HOLE_PITCH, HOLE_PITCH,
    on=s3d.Frame(
        (1.5875, TOP_Y - y_center, 101.6),
        normal=(0, -1, 0), up=(0, 0, 1),
    ),
)
s3d.hole(body, HOLE_RADIUS * 2, on=hole_frames)
notch = s3d.at(
    s3d.box("notch_tool", NOTCH_END_X - NOTCH_START_X, NOTCH_LENGTH, NOTCH_END_Z - NOTCH_START_Z),
    x=(NOTCH_START_X + NOTCH_END_X) / 2 - x_center,
    y=(TOP_FLANGE_BOTTOM + NOTCH_LENGTH / 2) - y_center,
    z=NOTCH_START_Z,
)
s3d.cut(body, notch)
