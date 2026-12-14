import sand3d as s3d
import math

NUM_TEETH = 12
PITCH_RADIUS = 30.0
FACE_WIDTH = 15.0
TOOTH_DEPTH = 5.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
ROOT_RADIUS = PITCH_RADIUS - TOOTH_DEPTH
TOOTH_WIDTH = (2 * math.pi * ROOT_RADIUS) / NUM_TEETH * 0.8
GROOVE_RADIUS = PITCH_RADIUS - GROOVE_WIDTH / 2

gear = s3d.cone("Gear", 2 * PITCH_RADIUS, FACE_WIDTH, d2=0)
gear = s3d.at(gear, z=FACE_WIDTH / 2)
teeth = s3d.at(
    s3d.box("Tooth", TOOTH_DEPTH, TOOTH_WIDTH, FACE_WIDTH),
    x=ROOT_RADIUS + TOOTH_DEPTH / 2,
    on=s3d.ring(NUM_TEETH, 0),
)
s3d.join(gear, teeth)
groove = s3d.at(
    s3d.cylinder("Oil groove cutter", 2 * GROOVE_RADIUS, GROOVE_DEPTH + 1.0),
    y=0.01 + GROOVE_DEPTH + GROOVE_DEPTH / 2,
    z=FACE_WIDTH / 2,
    rx=90,
)
s3d.cut(gear, groove)