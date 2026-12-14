import sand3d as s3d
import math
RADIUS = 103.56
MAIN_DEPTH = 88.646
OFFSET_DISTANCE = 25.4
END_DEPTH = 28.448
FINAL_DEPTH = 18.034
DRAFT_ANGLE = 3.0

body = s3d.cylinder("main", RADIUS * 2, MAIN_DEPTH)
body = s3d.at(body, z=OFFSET_DISTANCE)
extension = s3d.extrude("drafted_end", s3d.circle(RADIUS * 2), END_DEPTH, taper=DRAFT_ANGLE)
extension = s3d.at(extension, z=OFFSET_DISTANCE + MAIN_DEPTH)
collar = s3d.cylinder("collar", RADIUS * 2, FINAL_DEPTH)
collar = s3d.at(collar, z=OFFSET_DISTANCE - FINAL_DEPTH)
s3d.join(body, extension, collar)