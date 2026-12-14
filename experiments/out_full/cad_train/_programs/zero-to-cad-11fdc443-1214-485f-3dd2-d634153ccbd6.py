import sand3d as s3d

MAIN_RADIUS = 20.0
TOTAL_LENGTH = 80.0
SHOULDER_RADIUS = 25.0
SHOULDER_LENGTH = 10.0
PORT_RADIUS = 8.0
PORT_SPACING = 30.0
GROOVE_DEPTH = 3.0
CHAMFER_DISTANCE = 0.5

base = s3d.cylinder("Base", MAIN_RADIUS * 2, TOTAL_LENGTH)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_RADIUS * 2, SHOULDER_LENGTH), y=TOTAL_LENGTH / 2 - SHOULDER_LENGTH / 2)
s3d.join(base, shoulder)
s3d.hole(base, PORT_RADIUS * 2, depth=TOTAL_LENGTH + 2, on=s3d.grid(1, 2, 0, PORT_SPACING).turn(rx=90))
groove = s3d.at(s3d.cylinder("GrooveCutter", SHOULDER_RADIUS * 2, GROOVE_DEPTH), y=TOTAL_LENGTH / 2)
s3d.cut(base, groove)