import sand3d as s3d
import math

BODY_LENGTH = 100.0
BASE_DIAMETER = 60.0
TOP_DIAMETER = 30.0
SEGMENT_HEIGHT = 10.0
ROTATION_STEP = 30.0
PORT_DIAMETER = 6.0
PORT_LENGTH = BODY_LENGTH * 2

sections = [s3d.at(s3d.circle(BASE_DIAMETER))]
sections.append(s3d.at(s3d.circle(TOP_DIAMETER), z=SEGMENT_HEIGHT))
sections.extend(s3d.at(s3d.circle(BASE_DIAMETER * (TOP_DIAMETER / BASE_DIAMETER) ** (i / (BODY_LENGTH / SEGMENT_HEIGHT))), z=i * SEGMENT_HEIGHT) for i in range(2, 11))
body = s3d.loft("ValveBody", *sections)
for i in range(int(BODY_LENGTH / SEGMENT_HEIGHT)):
    z = (i + 0.5) * SEGMENT_HEIGHT
    radius = BASE_DIAMETER * (TOP_DIAMETER / BASE_DIAMETER) ** ((i + 0.5) / (BODY_LENGTH / SEGMENT_HEIGHT)) / 2
    offset = radius + PORT_DIAMETER / 2
    s3d.hole(body, PORT_DIAMETER, on=[s3d.Frame((offset, 0, z), normal=(1, 0, 0)), s3d.Frame((-offset, 0, z), normal=(1, 0, 0))], depth=PORT_LENGTH)