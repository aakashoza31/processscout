import sand3d as s3d
import math
PLATE_X = 80
PLATE_Y_BOTTOM = -68
PLATE_Y_TOP_LEFT = 55.24
PLATE_Y_TOP_RIGHT = 55
PLATE_THICKNESS = 3
EXTRUDE_OFFSET = 25
SMALL_HOLE_RADIUS = 5
CORNER_HOLE_RADIUS = 2.5
Y_CENTER = (PLATE_Y_BOTTOM + PLATE_Y_TOP_LEFT) / 2
# Rounded sketch coordinates for the first group of irregular small holes, recentered in y.
SMALL_HOLE_POINTS_A = [(-0.33, 6.51), (-25.33, 6.51), (44.67, 6.51), (24.67, 6.51), (-0.33, 51.51), (-0.33, -38.49), (-0.33, -18.49), (-0.33, 31.51), (-25.08, -18.24)]
# Rounded sketch coordinates for the remaining small holes, recentered in y.
SMALL_HOLE_POINTS_B = [(-10.94, -4.48), (10.28, 16.74), (24.42, 30.50), (-25.08, 31.26), (-10.94, 16.74), (10.28, -4.48), (-45.33, 6.51), (24.42, -18.24)]
SMALL_HOLE_POINTS = SMALL_HOLE_POINTS_A + SMALL_HOLE_POINTS_B
# Rounded sketch coordinates for the four corner mounting holes, recentered in y.
CORNER_HOLE_POINTS = [(-68.61, 49.07), (68.61, 50.82), (69.05, -52.96), (-68.11, -52.59)]
plate = s3d.extrude("Plate", s3d.poly([(-PLATE_X, PLATE_Y_BOTTOM - Y_CENTER), (PLATE_X, PLATE_Y_BOTTOM - Y_CENTER), (PLATE_X, PLATE_Y_TOP_RIGHT - Y_CENTER), (-PLATE_X, PLATE_Y_TOP_LEFT - Y_CENTER)]), PLATE_THICKNESS)
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=SMALL_HOLE_POINTS)
s3d.hole(plate, CORNER_HOLE_RADIUS * 2, on=CORNER_HOLE_POINTS)