import sand3d as s3d

THICKNESS = 17

# Outer trapezoid corner coordinates recentered to the sketch bounding-box centre, in mm.
outer_profile = s3d.poly([(-90.84, -48.31), (90.84, -48.31), (50.00, 48.31), (-50.00, 48.31)])
# Inner trapezoid corner coordinates recentered by the same XY offset, in mm.
inner_profile = s3d.poly([(-83.29, -43.31), (83.29, -43.31), (46.68, 43.31), (-46.68, 43.31)])
frame = s3d.extrude("ExtrudedFrame", outer_profile, THICKNESS)
inner_cut = s3d.extrude("inner_cut", inner_profile, THICKNESS)
s3d.cut(frame, inner_cut)