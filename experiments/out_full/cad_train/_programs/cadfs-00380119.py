import sand3d as s3d
PLATE_WIDTH = 152.4
PLATE_HEIGHT = 101.6
PLATE_THICKNESS = 3.175
RELIEF_HEIGHT = 6.35
MAIN_TEXT_SIZE = 16.0
SMALL_TEXT_SIZE = 6.0
NUMBER_TEXT_SIZE = 13.0
NAME_TEXT_SIZE = 7.0
plate = s3d.box("Embossed plaque", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# Source positions normalized to the plate centre.
main = s3d.extrude("For the Love", s3d.text("For the Love", MAIN_TEXT_SIZE), RELIEF_HEIGHT)
main = s3d.at(main, x=-25.0, y=25.0, z=PLATE_THICKNESS)
small = s3d.extrude("of the Game", s3d.text("of the Game", SMALL_TEXT_SIZE), RELIEF_HEIGHT)
small = s3d.at(small, x=-19.0, y=5.0, z=PLATE_THICKNESS)
emblem = s3d.cylinder("basketball", 20.0, RELIEF_HEIGHT)
emblem = s3d.at(emblem, x=-28.0, y=-27.0, z=PLATE_THICKNESS)
ring = s3d.torus("emblem rim", 20.0, 1.0)
ring = s3d.at(ring, x=-28.0, y=-27.0, z=PLATE_THICKNESS+1.0)
seam_a = s3d.extrude("seam", s3d.rect(1.0, 16.5), RELIEF_HEIGHT)
seam_a = s3d.at(seam_a, x=-28.0, y=-27.0, z=PLATE_THICKNESS, rz=-35.0)
seam_b = s3d.copy(seam_a)
seam_b = s3d.at(seam_b, rz=70.0)
number = s3d.extrude("#2", s3d.text("#2", NUMBER_TEXT_SIZE), RELIEF_HEIGHT)
number = s3d.at(number, x=46.0, y=21.0, z=PLATE_THICKNESS)
name = s3d.extrude("Amador", s3d.text("Amador", NAME_TEXT_SIZE), RELIEF_HEIGHT)
name = s3d.at(name, x=32.0, y=-29.0, z=PLATE_THICKNESS)
s3d.join(plate, main, small, emblem, ring, seam_a, seam_b, number, name)