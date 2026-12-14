import sand3d as s3d
PART_LENGTH = 117.0
PART_WIDTH = 23.4
PART_DEPTH = 7.8
EXTRUDE_OFFSET = 25.0
ENGRAVING_DEPTH = 1.0
TEXT_SIZE = 12.0
TEXT_EXTRUSION = 2.0
plate = s3d.extrude("Boaz_Mama_Plate", s3d.rect(PART_LENGTH, PART_WIDTH), PART_DEPTH)
engraving = s3d.extrude("Mama_Engraving", s3d.text("Mama", TEXT_SIZE), ENGRAVING_DEPTH + TEXT_EXTRUSION)
engraving = s3d.at(engraving, x=0, y=0, z=PART_DEPTH - ENGRAVING_DEPTH - TEXT_EXTRUSION)
s3d.cut(plate, engraving)