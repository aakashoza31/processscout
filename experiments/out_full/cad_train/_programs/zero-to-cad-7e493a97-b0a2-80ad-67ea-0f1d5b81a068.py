import sand3d as s3d

L = 80.0
H = 30.0
F = 20.0
t = 2.0
ft = 4.0
HOLE_DIA = 2.0
HOLE_SPACING = 10.0
CHAMFER_SIZE = 0.5

profile = s3d.poly([
    (-t, 0), (t, 0), (t, H / 2 - ft), (t + F, H / 2 - ft),
    (t + F, H / 2 + ft), (t, H / 2 + ft), (t, H), (-t, H),
    (-t, H / 2 + ft), (-t - F, H / 2 + ft), (-t - F, H / 2 - ft),
    (-t, H / 2 - ft),
])
beam = s3d.extrude("I_beam", profile, L)
beam = s3d.at(beam, y=-H / 2)
hole_face = s3d.Frame((t + F, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(beam, HOLE_DIA, on=s3d.grid(1, 7, 0, HOLE_SPACING, on=hole_face))