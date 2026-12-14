import sand3d as s3d

TOTAL_LENGTH = 42.2
REAR_LENGTH = 17.5
NOTCH_LENGTH = 22.2 - REAR_LENGTH
MAIN_DEPTH = 30
DEPTH_OFFSET = 25
REAR_HEIGHT = 13.7
NOTCH_HEIGHT = 5.7
FRONT_HEIGHT = 8.6
LIP_HEIGHT = 2.5
LIP_DEPTH = 4

front_length = TOTAL_LENGTH - 22.2
rear_depth_start = DEPTH_OFFSET
rear_depth_end = DEPTH_OFFSET + 5

profile = s3d.poly([
    (0, 0),
    (TOTAL_LENGTH, 0),
    (TOTAL_LENGTH, FRONT_HEIGHT),
    (22.2, FRONT_HEIGHT),
    (22.2, NOTCH_HEIGHT),
    (REAR_LENGTH, NOTCH_HEIGHT),
    (REAR_LENGTH, REAR_HEIGHT),
    (0, REAR_HEIGHT),
])
body = s3d.extrude("body", profile, MAIN_DEPTH)
body = s3d.at(body, rx=90, y=MAIN_DEPTH, x=-TOTAL_LENGTH / 2)
lip = s3d.box("lip", TOTAL_LENGTH - REAR_LENGTH, LIP_DEPTH, LIP_HEIGHT)
lip = s3d.at(lip, x=(REAR_LENGTH + TOTAL_LENGTH) / 2 - TOTAL_LENGTH / 2, y=DEPTH_OFFSET + LIP_DEPTH / 2 - MAIN_DEPTH / 2)
s3d.join(body, lip)