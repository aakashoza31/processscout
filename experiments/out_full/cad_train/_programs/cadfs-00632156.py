import sand3d as s3d
import math

X_LEFT = 13.39
X_RIGHT = 27.23
Y_BOTTOM = -28.42
Y_TOP = -18.2
AXIS_START_X = -22.71
AXIS_START_Y = -17.3
AXIS_END_X = 35.94
AXIS_END_Y = 27.52

axis_x = AXIS_END_X - AXIS_START_X
axis_y = AXIS_END_Y - AXIS_START_Y
axis_length = math.hypot(axis_x, axis_y)
ux = axis_x / axis_length
uy = axis_y / axis_length
angle = math.degrees(math.atan2(uy, ux))
points = [(X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_TOP), (X_LEFT, Y_TOP)]
coordinates = [((x - AXIS_START_X) * ux + (y - AXIS_START_Y) * uy,
                abs(-(x - AXIS_START_X) * uy + (y - AXIS_START_Y) * ux))
               for x, y in points]
axial_min = min(p[0] for p in coordinates)
axial_max = max(p[0] for p in coordinates)
radial_max = max(p[1] for p in coordinates)
profile = [(radius, axial - (axial_min + axial_max) / 2) for axial, radius in coordinates]
solid = s3d.revolve("Revolved solid", profile)
solid = s3d.at(solid, x=0, y=0, z=radial_max, ry=90, rz=angle)
