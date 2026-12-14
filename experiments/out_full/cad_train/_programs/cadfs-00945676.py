import sand3d as s3d

HUB_INNER_RADIUS = 11.15
HUB_OUTER_RADIUS = 13.15
RIM_INNER_RADIUS = 28.0
RIM_OUTER_RADIUS = 30.0
THICKNESS = 7.0
OFFSET = 25.0

hub = s3d.extrude("Hub", s3d.circle(HUB_OUTER_RADIUS * 2), THICKNESS)
s3d.hole(hub, HUB_INNER_RADIUS * 2)
rim = s3d.extrude("Rim", s3d.circle(RIM_OUTER_RADIUS * 2), THICKNESS)
s3d.hole(rim, RIM_INNER_RADIUS * 2)
# Arc-boundary points in the source sketch, translated vertically to the origin.
spoke1 = s3d.extrude("Spoke1", s3d.poly([(-21.43, 18.03), (-17.14, 11.69), (-11.25, 6.82), (-9.24, 9.35), (-14.85, 14.25), (-19.74, 19.86)]), THICKNESS)
spoke2 = s3d.extrude("Spoke2", s3d.poly([(-24.99, -12.63), (-18.14, -9.72), (-11.75, -5.90), (-9.96, -8.59), (-16.41, -12.69), (-23.76, -14.81)]), THICKNESS)
spoke3 = s3d.extrude("Spoke3", s3d.poly([(4.29, -27.67), (3.63, -20.26), (1.98, -13.00), (5.09, -12.12), (7.00, -19.53), (6.74, -27.18)]), THICKNESS)
spoke4 = s3d.extrude("Spoke4", s3d.poly([(27.64, -4.47), (20.39, -2.80), (12.98, -2.13), (13.10, 1.09), (20.74, 0.62), (27.93, -1.99)]), THICKNESS)
spoke5 = s3d.extrude("Spoke5", s3d.poly([(12.79, 24.91), (8.97, 18.52), (6.04, 11.68), (3.01, 12.80), (5.82, 19.92), (10.52, 25.95)]), THICKNESS)
wheel = s3d.join(hub, rim, spoke1, spoke2, spoke3, spoke4, spoke5)
