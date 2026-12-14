import sand3d as s3d

X0 = -6.88
Y0 = 42.79
X1 = -25.09
Y1 = -5.13
X2 = 20.48
Y2 = -31.43
X3 = 40.89
Y3 = 3.95
EXTRUSION_DEPTH = 25

profile = s3d.poly([(X0, Y0), (X1, Y1), (X2, Y2), (X3, Y3)])
sketch = s3d.extrude("ExtrudedSketch", profile, EXTRUSION_DEPTH)
s3d.at(sketch, x=-(X0 + X1 + X2 + X3) / 4, y=-(Y0 + Y1 + Y2 + Y3) / 4)