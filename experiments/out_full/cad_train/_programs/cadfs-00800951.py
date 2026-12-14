import sand3d as s3d
import math

SHAFT_RADIUS = 4.0
OVERALL_LENGTH = 32.0
END_SHAFT_LENGTH = 8.0
FLANGE_HALF_LENGTH = 8.0
FLANGE_RADIUS = SHAFT_RADIUS + FLANGE_HALF_LENGTH * math.sqrt(3.0)

shaft = s3d.cylinder("RevolvedProfile", SHAFT_RADIUS * 2, OVERALL_LENGTH)
first_shoulder = s3d.at(s3d.cone("first_shoulder", SHAFT_RADIUS * 2, FLANGE_HALF_LENGTH, d2=FLANGE_RADIUS * 2), z=END_SHAFT_LENGTH)
second_shoulder = s3d.at(s3d.cone("second_shoulder", FLANGE_RADIUS * 2, FLANGE_HALF_LENGTH, d2=SHAFT_RADIUS * 2), z=OVERALL_LENGTH / 2)
s3d.join(shaft, first_shoulder, second_shoulder)
