import sand3d as s3d

INNER_RADIUS = 100.0
OUTER_RADIUS = 105.0
BODY_DEPTH = 50.0
HALF_WIDTH = 66.14
PLANE_OFFSET = 75.0
SEGMENT_COUNT = 128

body = s3d.cylinder("Body", 2 * INNER_RADIUS, BODY_DEPTH)
extension_length = OUTER_RADIUS - PLANE_OFFSET
extension_width = 2 * HALF_WIDTH
extension = s3d.box("Extension", extension_width, extension_length, BODY_DEPTH)
extension = s3d.at(extension, y=(PLANE_OFFSET + OUTER_RADIUS) / 2)
other_extension = s3d.transform(s3d.copy(extension), mirror="y")
s3d.join(body, extension, other_extension)