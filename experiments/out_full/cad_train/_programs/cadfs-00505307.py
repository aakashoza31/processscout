import sand3d as s3d

X0 = -63.48
X1 = 0.0
X2 = 28.14
X3 = 36.98
X4 = 75.59
Y0 = 0.0
Y1 = -12.93
R = 0.5
H = 1.0

# Rounded offset-boundary coordinates in millimetres, shifted to centre the XY bounds.
outline = [(-69.54, 6.96), (-6.05, 6.96), (22.19, -5.96), (30.93, -5.96), (69.54, 6.96), (69.44, 6.46), (30.91, -6.46), (22.10, -6.46), (-6.05, 5.96), (-69.54, 5.96)]
profile = s3d.poly(outline, fillet=0.05)
s3d.extrude("mesh", profile, H)
