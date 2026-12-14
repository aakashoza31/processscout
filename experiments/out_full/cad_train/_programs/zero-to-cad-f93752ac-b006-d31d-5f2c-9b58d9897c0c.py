import sand3d as s3d
import math
OVERALL_LENGTH = 80.0
OVERALL_HEIGHT = 60.0
OVERALL_WIDTH = 30.0
MID_WIDTH = 15.0
HOLE_DIAMETER = 6.0
CHAMFER_DIST = 1.0
body = s3d.loft("LoftedYoke", s3d.at(s3d.rect(OVERALL_WIDTH, OVERALL_LENGTH), z=0), s3d.at(s3d.rect(MID_WIDTH, OVERALL_LENGTH), z=OVERALL_HEIGHT / 2), s3d.at(s3d.rect(OVERALL_WIDTH, OVERALL_LENGTH), z=OVERALL_HEIGHT))
s3d.hole(body, HOLE_DIAMETER)
s3d.chamfer(body, CHAMFER_DIST, angle=math.degrees(0.5))