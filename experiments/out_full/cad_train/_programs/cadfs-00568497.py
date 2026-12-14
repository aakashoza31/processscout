import sand3d as s3d
OUTER_RADIUS = 16.6878
HALF_WIDTH = 12.7
HALF_HEIGHT = 10.6045
OFFSET_DISTANCE = 25.4
EXTRUSION_DEPTH = 25.4
body = s3d.cylinder("Extruded sketch", 2 * OUTER_RADIUS, EXTRUSION_DEPTH)
body = s3d.at(body, z=OFFSET_DISTANCE)
body = s3d.cut(body, s3d.at(s3d.box("rectangular cutter", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, EXTRUSION_DEPTH), z=OFFSET_DISTANCE))