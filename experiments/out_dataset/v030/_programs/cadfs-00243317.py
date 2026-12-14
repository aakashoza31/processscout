import sand3d as s3d

PLATE_WIDTH = 406.4
PLATE_HEIGHT = 190.5
PLATE_THICKNESS = 3.175
OUTER_RADIUS = 3.175
HOLE_RADIUS = 1.89865
SLOT_WIDTH = 25.4
SLOT_HEIGHT = 57.15
SLOT_RADIUS = 3.175

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=OUTER_RADIUS), PLATE_THICKNESS)
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(-149.6, 16.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(-149.6, -63.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(-85.6, -63.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(-32.0, 16.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(-32.0, -63.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(32.0, 16.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(32.0, -63.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(-85.6, 16.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(7, 1, 50.8).move(y=-82.55))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(85.6, -55.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(85.6, 8.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(149.6, 8.5))
plate = s3d.hole(plate, HOLE_RADIUS * 2, on=(149.6, -55.5))
slots = s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, r=SLOT_RADIUS), PLATE_THICKNESS)
slots = s3d.at(slots, on=[s3d.Frame((-176.4, -23.5, 0)), s3d.Frame((-58.8, -23.5, 0)), s3d.Frame((58.8, -23.5, 0)), s3d.Frame((177.39161055955017, -23.667963221669204, 0))])
plate = s3d.cut(plate, slots)