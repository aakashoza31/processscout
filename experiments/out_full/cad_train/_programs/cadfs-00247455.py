import sand3d as s3d
import math

MAJOR_RADIUS = 685.8
MINOR_RADIUS = 355.6
TUBE_RADIUS = 25.4

# Eight symmetric stations on the elliptical centreline, including the diagonal-radius points.
CENTERLINE_STATIONS = [(MAJOR_RADIUS, 0, 0), (MAJOR_RADIUS / math.sqrt(2), MINOR_RADIUS / math.sqrt(2), 0), (0, MINOR_RADIUS, 0), (-MAJOR_RADIUS / math.sqrt(2), MINOR_RADIUS / math.sqrt(2), 0), (-MAJOR_RADIUS, 0, 0), (-MAJOR_RADIUS / math.sqrt(2), -MINOR_RADIUS / math.sqrt(2), 0), (0, -MINOR_RADIUS, 0), (MAJOR_RADIUS / math.sqrt(2), -MINOR_RADIUS / math.sqrt(2), 0)]
path = s3d.spline(CENTERLINE_STATIONS, closed=True)
ring = s3d.at(s3d.sweep("Elliptical ring", s3d.circle(2 * TUBE_RADIUS), path, frenet=True), z=TUBE_RADIUS)
