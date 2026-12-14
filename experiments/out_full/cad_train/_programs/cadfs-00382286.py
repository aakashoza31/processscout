import sand3d as s3d
PLATE_WIDTH = 152.4
PLATE_LENGTH = 355.6
PLATE_THICKNESS = 3.175
END_SPACING = 355.6
END_PLATE_WIDTH = 152.4
END_PLATE_HEIGHT = 101.6
END_PLATE_DEPTH = 12.7
END_CHAMFER = 12.7
LARGE_RADIUS = 50.8
LARGE_DEPTH = 6.35
PIN_RADIUS = 6.35
PIN_DEPTH = 12.7

web = s3d.at(s3d.extrude("central_plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), PLATE_THICKNESS), z=(END_PLATE_HEIGHT - PLATE_THICKNESS) / 2)

def end_assembly(sign):
    support = s3d.at(s3d.extrude("end_support", s3d.rect(END_PLATE_WIDTH, END_PLATE_DEPTH), END_PLATE_HEIGHT), y=sign * END_SPACING / 2)
    s3d.chamfer(support, END_CHAMFER)
    outer_y = sign * (END_SPACING / 2 + END_PLATE_DEPTH / 2)
    flange = s3d.extrude("circular_flange", s3d.circle(LARGE_RADIUS * 2), LARGE_DEPTH, on=s3d.Frame((0, outer_y, END_PLATE_HEIGHT / 2), normal=(0, sign, 0)))
    pin_y = sign * (END_SPACING / 2 + END_PLATE_DEPTH / 2 + LARGE_DEPTH)
    pin = s3d.extrude("axle_boss", s3d.circle(PIN_RADIUS * 2), PIN_DEPTH, on=s3d.Frame((0, pin_y, END_PLATE_HEIGHT / 2), normal=(0, sign, 0)))
    return support, flange, pin

supports = []
flanges = []
pins = []
for side in (-1, 1):
    support, flange, pin = end_assembly(side)
    supports.append(support)
    flanges.append(flange)
    pins.append(pin)
s3d.join(web, supports, flanges, pins)