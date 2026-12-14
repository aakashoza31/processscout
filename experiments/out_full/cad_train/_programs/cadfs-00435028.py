import sand3d as s3d

HALF_LENGTH = 82.5
HALF_WIDTH = 27.5
LENGTH = 2 * HALF_LENGTH
WIDTH = 2 * HALF_WIDTH
THICKNESS = 10
ENGRAVING_DEPTH = 1
TEXT_SIZE = 18
TEXT_EXTRUSION = ENGRAVING_DEPTH * 2
TEXT_BASE_HEIGHT = THICKNESS - ENGRAVING_DEPTH

plaque = s3d.box("Breadboard", LENGTH, WIDTH, THICKNESS)
lettering = s3d.extrude("BreadboardText", s3d.text("Breadboard", TEXT_SIZE), TEXT_EXTRUSION)
lettering = s3d.at(lettering, z=TEXT_BASE_HEIGHT)
s3d.cut(plaque, lettering)