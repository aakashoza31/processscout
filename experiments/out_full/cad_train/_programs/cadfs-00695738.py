import sand3d as s3d

X0 = -56.88
X1 = -51.88
X2 = -36.88
X3 = -31.88
X4 = -16.88
X5 = -11.88
X6 = -8.88
X7 = -4.38
X8 = 3.12
X9 = 10.62
X10 = 15.12
X11 = 18.12
X12 = 23.12
X13 = 38.12
X14 = 43.12
X15 = 58.12
X16 = 63.12
Y0 = -31.8
Y1 = -27.8
Y2 = -26.8
Y3 = 1.2
Y4 = 2.2
Y5 = 6.2
Y6 = 9.2
Y7 = 11.2
Y8 = 41.2
Y9 = 42.2
Y10 = 46.2
Y11 = 50.2
CORNER_RADIUS = 5.0
HOLE_RADIUS = 2.0
PLATE_THICKNESS = 2.5
SLOT_DEPTH = 25.0

CX = (X0 + X16) / 2
CY = (Y0 + Y11) / 2
profile = s3d.poly([
    (X1-CX,Y5-CY), (X4-CX,Y5-CY), (X4-CX,Y8-CY),
    s3d.arc(center=(X5-CX,Y8-CY), r=CORNER_RADIUS, start=180, end=90),
    (X11-CX,Y10-CY),
    s3d.arc(center=(X11-CX,Y8-CY), r=CORNER_RADIUS, start=90, end=0),
    (X12-CX,Y5-CY), (X15-CX,Y5-CY),
    s3d.arc(center=(X15-CX,Y3-CY), r=CORNER_RADIUS, start=90, end=0),
    (X16-CX,Y2-CY),
    s3d.arc(center=(X15-CX,Y2-CY), r=CORNER_RADIUS, start=0, end=-90),
    (X10-CX,Y0-CY), (X10-CX,Y1-CY), (X6-CX,Y1-CY), (X6-CX,Y0-CY), (X1-CX,Y0-CY),
    s3d.arc(center=(X1-CX,Y2-CY), r=CORNER_RADIUS, start=-90, end=-180),
    (X0-CX,Y3-CY),
    s3d.arc(center=(X1-CX,Y3-CY), r=CORNER_RADIUS, start=180, end=90),
])
plate = s3d.extrude("plate", profile, PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, X11-X5, Y8-Y7).move(y=(Y7+Y8)/2-CY))
s3d.pocket(plate, s3d.ellipse(X10-X6, Y5-Y4), depth=PLATE_THICKNESS, on=s3d.Frame((0, (Y4+Y5)/2-CY, PLATE_THICKNESS)))