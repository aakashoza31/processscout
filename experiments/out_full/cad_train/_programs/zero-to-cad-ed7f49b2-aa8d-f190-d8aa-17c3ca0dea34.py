import sand3d as s3d

LENGTH = 80
DEPTH = 40
THICKNESS = 6
CORNER_RADIUS = 2
SLOT_WIDTH = 2
SLOT_LENGTH = 4
SLOT_PITCH = 14
PLATE = s3d.extrude("plate", s3d.poly([(-40, -20), (40, -20), (40, 20), (20, 20), (20, 14), (-40, 14)], fillet=CORNER_RADIUS), THICKNESS)
s3d.hole(PLATE, SLOT_WIDTH, on=s3d.grid(5, 1, SLOT_PITCH))