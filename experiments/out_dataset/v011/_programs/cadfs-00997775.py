import sand3d as s3d

BASE_RADIUS = 60.33
BASE_HEIGHT = 36.068
LETTER_HEIGHT = 53.848
LABEL_SIZE = 18.0
BASE_OFFSET = 25.4

base = s3d.cylinder("Base", 2 * BASE_RADIUS, BASE_HEIGHT)
label = s3d.extrude("Label", s3d.text("113-27", LABEL_SIZE), LETTER_HEIGHT)
label = s3d.at(label, z=BASE_HEIGHT)
s3d.join(base, label)