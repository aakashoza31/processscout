import sand3d as s3d

X_MIN = -54.24
X_MAX = 123.56
Y_MIN = -6.62
Y_MAX = 107.68
THICKNESS = 3.175
LEFT_CORNER_RADIUS = 7.62
RIGHT_CORNER_RADIUS = 57.15
CENTER_X = (X_MIN + X_MAX) / 2
CENTER_Y = (Y_MIN + Y_MAX) / 2
SLOT_X_MIN = -39.96
SLOT_X_MAX = 36.24
SLOT_WIDTH = SLOT_X_MAX - SLOT_X_MIN
SLOT_Y0 = -6.62
SLOT_Y1 = 2.91
SLOT_Y2 = 98.16
SLOT_Y3 = 107.68
SMALL_HOLE_DIAMETER = 3.556
DIAMETER_381 = 3.81
DIAMETER_4572 = 4.572
DIAMETER_3175 = 3.175

plate = s3d.extrude("Plate", s3d.poly([
    (X_MIN + LEFT_CORNER_RADIUS, Y_MIN),
    (X_MAX - RIGHT_CORNER_RADIUS, Y_MIN),
    s3d.arc(center=(X_MAX - RIGHT_CORNER_RADIUS, (Y_MIN + Y_MAX) / 2), r=RIGHT_CORNER_RADIUS, start=-90, end=90),
    (X_MIN + LEFT_CORNER_RADIUS, Y_MAX),
    s3d.arc(center=(X_MIN + LEFT_CORNER_RADIUS, Y_MAX - LEFT_CORNER_RADIUS), r=LEFT_CORNER_RADIUS, start=90, end=180),
    s3d.arc(center=(X_MIN + LEFT_CORNER_RADIUS, Y_MIN + LEFT_CORNER_RADIUS), r=LEFT_CORNER_RADIUS, start=180, end=270),
]), THICKNESS)
plate = s3d.at(plate, x=-CENTER_X, y=-CENTER_Y)
s3d.cut(plate,
    s3d.at(s3d.extrude("upper slot", s3d.rect(SLOT_WIDTH, SLOT_Y3 - SLOT_Y2), THICKNESS * 3), x=(SLOT_X_MIN + SLOT_X_MAX)/2-CENTER_X, y=(SLOT_Y2 + SLOT_Y3)/2-CENTER_Y, z=-THICKNESS),
    s3d.at(s3d.extrude("lower slot", s3d.rect(SLOT_WIDTH, SLOT_Y1 - SLOT_Y0), THICKNESS * 3), x=(SLOT_X_MIN + SLOT_X_MAX)/2-CENTER_X, y=(SLOT_Y0 + SLOT_Y1)/2-CENTER_Y, z=-THICKNESS))
# Through-hole centres by diameter, rounded to 0.01 mm from the original sketch.
SMALL_HOLES = [(-6.62, 8.83), (-6.62, 46.78), (-6.62, 54.29), (-6.62, 92.24), (6.08, 8.83), (6.08, 46.78), (6.08, 54.29), (6.08, 92.24)]
HOLES_381 = [(-22.49,31.48), (-22.49,69.58), (-19.32,12.43), (-19.32,88.63), (56.88,88.63), (56.88,12.43)]
HOLES_4572 = [(76.44,35.42), (76.44,65.65), (100.82,35.42), (100.82,65.65)]
HOLES_3175 = [(81.08,2.91), (90.98,25.01), (90.98,76.06), (81.08,98.16)]
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=[(x-CENTER_X, y-CENTER_Y) for x,y in SMALL_HOLES])
s3d.hole(plate, DIAMETER_381, on=[(x-CENTER_X, y-CENTER_Y) for x,y in HOLES_381])
s3d.hole(plate, DIAMETER_4572, on=[(x-CENTER_X, y-CENTER_Y) for x,y in HOLES_4572])
s3d.hole(plate, DIAMETER_3175, on=[(x-CENTER_X, y-CENTER_Y) for x,y in HOLES_3175])