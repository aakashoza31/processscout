import sand3d as s3d

LENGTH = 260.35
WIDTH = 25.4
HEIGHT = 25.4
END_SLOT_START = 242.71
END_SLOT_LOWER = 9.525
END_SLOT_UPPER = 15.875
HOLE_CENTER_X = 12.7
HOLE_CENTER_Y = WIDTH / 2
HOLE_RADIUS = 6.35

body = s3d.box("body", LENGTH, WIDTH, HEIGHT)
slot_length = LENGTH - END_SLOT_START
slot_height = END_SLOT_UPPER - END_SLOT_LOWER
slot_center_x = (LENGTH - END_SLOT_START) / 2
slot_center_z = END_SLOT_LOWER + slot_height / 2
slot = s3d.at(s3d.box("end slot", slot_length, WIDTH, slot_height), x=slot_center_x, z=slot_center_z)
s3d.cut(body, slot)
s3d.hole(body, HOLE_RADIUS * 2, on=(HOLE_CENTER_X - LENGTH / 2, 0))