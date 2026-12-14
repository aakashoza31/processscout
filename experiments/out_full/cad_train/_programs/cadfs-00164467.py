import sand3d as s3d

OUTER_RADIUS = 40.0
THICKNESS = 3.0
TEXT_SIZE = 14.0
TEXT_DEPTH = THICKNESS + 2.0
TEXT_STRING = "アラン"

part = s3d.cylinder("CircularPart", OUTER_RADIUS * 2, THICKNESS)
s3d.at(part, z=-THICKNESS / 2)
text = s3d.extrude("SketchText", s3d.text(TEXT_STRING, TEXT_SIZE), TEXT_DEPTH)
s3d.at(text, z=-TEXT_DEPTH / 2)
s3d.cut(part, text)