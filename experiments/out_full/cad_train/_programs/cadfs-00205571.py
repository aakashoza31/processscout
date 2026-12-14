import sand3d as s3d
import math

BASE_RADIUS = 3.9116
BASE_DEPTH = 4.699
STEM_RADIUS = 2.3876
STEM_DEPTH = 12.7
SOCKET_APOTHEM = 2.032
SOCKET_DEPTH = 2.794

body = s3d.cylinder("SteppedSolid", BASE_RADIUS * 2, BASE_DEPTH)
stem = s3d.at(s3d.cylinder("Stem", STEM_RADIUS * 2, STEM_DEPTH), z=BASE_DEPTH)
s3d.join(body, stem)
s3d.pocket(body, s3d.polygon(6, 2 * SOCKET_APOTHEM / math.cos(math.radians(30))), depth=SOCKET_DEPTH, on=body.face("bottom").turn(rz=58))
