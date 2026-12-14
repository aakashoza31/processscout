import sand3d as s3d

TUBE_RADIUS = 15.0
PATH_SEGMENTS = 64
CIRCLE_SEGMENTS = 24
# Translated source sketch points in millimetres, rounded to 0.01;
# x and y are centred on the tube bounds and z places the base at zero.
PATH_POINTS = [(-325.00, -14.50, 15.00), (-265.00, -14.50, 15.00), (-247.68, -10.56, 15.00), (-233.78, 0.50, 15.00), (-215.26, 13.43, 15.00), (-192.70, 14.27, 15.00), (-118.28, 0.21, 15.00), (-42.70, -4.50, 15.00), (325.00, -4.50, 15.00)]

PATH = s3d.spline(PATH_POINTS)
TUBE = s3d.sweep("Swept solid", s3d.circle(TUBE_RADIUS * 2), PATH)