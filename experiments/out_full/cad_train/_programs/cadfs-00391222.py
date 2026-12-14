import sand3d as s3d
import math
OUTER_RADIUS = 6.5
BORE_RADIUS = 3.25
LOBE_RADIUS = 1.6
LOBE_CIRCLE_RADIUS = 5.64 / math.sin(math.pi / 3.0)
EXTRUSION_DEPTH = 68.0
LOBE_COUNT = 6
body = s3d.cylinder("Main extrusion", OUTER_RADIUS * 2, EXTRUSION_DEPTH)
lobes = s3d.at(s3d.cylinder("Lobe", LOBE_RADIUS * 2, EXTRUSION_DEPTH), on=s3d.ring(LOBE_COUNT, LOBE_CIRCLE_RADIUS, start=90))
s3d.join(body, lobes)
s3d.hole(body, BORE_RADIUS * 2)
