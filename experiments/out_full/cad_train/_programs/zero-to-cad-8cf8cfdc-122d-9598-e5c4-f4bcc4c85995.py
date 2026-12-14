import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
HUB_DIAMETER = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 5.0
RIB_COUNT = 3
SENSOR_HOLE_DIAMETER = 4.0
SENSOR_HOLE_OFFSET = 23.0
CHAMFER_DISTANCE = 0.3

def rib(radius):
    ring = s3d.extrude("Raised rib", s3d.circle(2 * (radius + RIB_THICKNESS / 2)), RIB_HEIGHT)
    s3d.hole(ring, 2 * (radius - RIB_THICKNESS / 2))
    return s3d.at(ring, z=PLATE_THICKNESS - RIB_HEIGHT / 2)

plate = s3d.extrude("Base plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, HUB_DIAMETER)
ribs = [rib(HUB_DIAMETER / 2 + i * (RIB_THICKNESS + RIB_SPACING)) for i in (1, 2, 3)]
s3d.join(plate, ribs)
s3d.hole(plate, SENSOR_HOLE_DIAMETER, on=(SENSOR_HOLE_OFFSET, 0))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")