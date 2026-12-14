import sand3d as s3d

L = 80.0
W = 50.0
H = 30.0
t = 2.0
latch_width = 30.0
latch_thickness = 4.0
latch_height = 5.0
latch_gap_width = 20.0
latch_gap_thickness = 1.0
latch_gap_depth = 2.0
vent_rows = 5
vent_cols = 4
vent_spacing_x = 8.0
vent_spacing_y = 6.0
vent_diameter = 2.0
chamfer = 0.5

body = s3d.extrude("enclosure", s3d.rect(L, W, chamfer=chamfer), H)
cavity = s3d.extrude("cavity", s3d.rect(L-2*t, W-2*t, chamfer=chamfer), H)
s3d.cut(body, cavity)
latch = s3d.at(s3d.box("latch", latch_width, latch_height, latch_thickness), y=W/2+latch_height/2, z=0)
s3d.join(body, latch)
notch = s3d.box("notch", latch_gap_width, latch_gap_depth+t, latch_gap_thickness)
notch = s3d.at(notch, y=W/2+latch_height-latch_gap_depth/2, z=latch_thickness-latch_gap_thickness/2)
s3d.cut(body, notch)
side = s3d.Frame((L/2, 0, H/2), normal=(1, 0, 0), up=(0, 0, 1))
frames = s3d.grid(vent_cols, vent_rows, px=vent_spacing_x, py=vent_spacing_y, on=side)
s3d.hole(body, vent_diameter, depth=t+2*t, on=frames)
