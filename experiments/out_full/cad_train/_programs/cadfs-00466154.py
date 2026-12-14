import sand3d as s3d

X0 = 33.14
Y0 = 55.15
X1 = -48.72
Y1 = 55.15
X2 = -62.26
Y2 = 0
X3 = -23.25
Y3 = -52.74
X4 = 36.06
Y4 = -53.84
X5 = 67.55
Y5 = 1.48
DEPTH = 25.4

# Source sketch vertices, translated so the outline's bounding box is centred.
outline = [
    (X0, Y0),
    (X1, Y1),
    (X2, Y2),
    (X3, Y3),
    (X4, Y4),
    (X5, Y5),
]
plate = s3d.extrude("ExtrudedSketch", s3d.poly(outline), DEPTH)
s3d.at(plate, x=-(X2 + X5) / 2, y=-(Y4 + Y0) / 2)