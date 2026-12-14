import sand3d as s3d

OUTER_WIDTH = 213.36
OUTER_HEIGHT = 146.05
PLATE_THICKNESS = 3.1496
RECESS_LEFT = -102.73
RECESS_RIGHT = 102.56
RECESS_BOTTOM = -70.485
OUTER_TOP = 73.025
RECESS_DEPTH = 1.778

recess_width = RECESS_RIGHT - RECESS_LEFT
recess_height = OUTER_TOP - RECESS_BOTTOM
recess_center_x = (RECESS_LEFT + RECESS_RIGHT) / 2
recess_center_y = (RECESS_BOTTOM + OUTER_TOP) / 2
plate = s3d.at(s3d.box("Plate", OUTER_WIDTH, OUTER_HEIGHT, PLATE_THICKNESS), z=-PLATE_THICKNESS / 2)
s3d.pocket(plate, s3d.rect(recess_width, recess_height + PLATE_THICKNESS), depth=RECESS_DEPTH, on=s3d.Frame((recess_center_x, recess_center_y + PLATE_THICKNESS / 2, PLATE_THICKNESS / 2), normal=(0, 0, 1)))