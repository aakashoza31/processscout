import sand3d as s3d

PLATE_WIDTH = 120
PLATE_HEIGHT = 190
PLATE_THICKNESS = 2
CORNER_RADIUS = 7
LARGE_HOLE_DIAMETER = 45
LARGE_HOLE_X = 0
LARGE_HOLE_Y = 52.5
SLOT_WIDTH = 20
SLOT_HEIGHT = 8
SLOT_RADIUS = 3
SLOT_X = 0
SLOT_Y = -65

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS, both=True)
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=(LARGE_HOLE_X, LARGE_HOLE_Y))
s3d.hole(plate, 11, on=(35, -65))
s3d.hole(plate, 11, on=(35, -45))
s3d.hole(plate, 10, on=(-40, 65))
s3d.hole(plate, 10, on=(-40, 50))
s3d.hole(plate, 4.5, on=(-40, 35))
s3d.hole(plate, 10, on=(-40, 20))
s3d.hole(plate, 2, on=[(-27.5, 90), (27.5, 90), (-55, 60), (-55, 0), (-55, -60), (55, 60), (55, 0), (55, -60), (-27.5, -90), (27.5, -90)])
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, r=SLOT_RADIUS), PLATE_THICKNESS + 2)
slot = s3d.at(slot, x=SLOT_X, y=SLOT_Y, z=-PLATE_THICKNESS / 2 - 1)
s3d.cut(plate, slot)