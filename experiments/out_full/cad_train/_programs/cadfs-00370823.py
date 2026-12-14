import sand3d as s3d

BASE_DEPTH = 6.35
RIM_HEIGHT = 2.54

# Centred XY coordinates for the measured outer tray outline, in millimetres.
outer_profile = [(-39.27, 11.14), (-55.00, -10.49), (-17.90, -10.49), (-17.90, -20.84), (13.82, -20.84), (13.82, -10.49)] + [(42.36, -10.49), (55.00, 11.14), (15.22, 11.14), (15.22, 20.84), (-16.11, 20.84), (-16.11, 11.14)]
# Centred XY coordinates for the measured inner tray outline, in millimetres.
inner_profile = [(-37.20, 7.07), (-47.02, -6.43), (-13.83, -6.43), (-13.83, -16.78), (9.76, -16.78), (9.76, -6.43)] + [(39.03, -6.43), (46.92, 7.07), (10.16, 7.07), (10.16, 16.78), (-13.05, 16.78), (-13.05, 7.07)]

tray = s3d.extrude("tray", s3d.poly(outer_profile), BASE_DEPTH + RIM_HEIGHT)
cavity = s3d.at(s3d.extrude("cavity", s3d.poly(inner_profile), RIM_HEIGHT), z=BASE_DEPTH)
s3d.cut(tray, cavity)