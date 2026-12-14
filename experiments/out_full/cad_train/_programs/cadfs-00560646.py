import sand3d as s3d

PLATE_RADIUS = 30.45
PLATE_DEPTH = 3.0
PLATE_BASE_Z = 25.0
ENGRAVING_DEPTH = 1.0
TEXT_SIZE = 10.0
TEXT_CONTENT = "60.9"

plate = s3d.cylinder("Plate", PLATE_RADIUS * 2, PLATE_DEPTH)
s3d.at(plate, z=PLATE_BASE_Z)
text = s3d.extrude("EngravingText", s3d.text(TEXT_CONTENT, TEXT_SIZE), ENGRAVING_DEPTH + 0.2)
s3d.at(text, z=PLATE_BASE_Z + PLATE_DEPTH - ENGRAVING_DEPTH)
s3d.cut(plate, text)