import sand3d as s3d
PLATE_WIDTH = 90.0
PLATE_HEIGHT = 65.0
PLATE_DEPTH = 3.0
EMBOSS_DEPTH = 2.0
TEXT_SIZE = 12.0
plate = s3d.box("EmbossedPlate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
letter_profile = s3d.text("Jackson\n5e B", TEXT_SIZE)
lettering = s3d.extrude("JacksonText", letter_profile, EMBOSS_DEPTH * 2)
s3d.join(plate, lettering)