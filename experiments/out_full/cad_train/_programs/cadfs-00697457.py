import sand3d as s3d

DIAMETER = 50.75
LENGTH = 76.2
SHAFT_DIAMETER = 4.0
TOTAL_LENGTH = 101.6

body = s3d.at(s3d.cylinder("roller", DIAMETER, LENGTH), rx=90, y=LENGTH / 2)
shaft = s3d.at(s3d.cylinder("axle", SHAFT_DIAMETER, TOTAL_LENGTH), rx=90, y=TOTAL_LENGTH / 2)
s3d.join(body, shaft)