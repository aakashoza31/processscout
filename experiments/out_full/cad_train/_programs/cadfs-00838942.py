import sand3d as s3d

PLATE_HALF_LENGTH = 92.075
PLATE_HALF_WIDTH = 50.8
PLATE_THICKNESS = 2.0
PLATE_BOTTOM_Z = 25.4
CORNER_HOLE_RADIUS = 1.5
CORNER_HOLE_X = 85.725
CORNER_HOLE_Y = 44.45
RING_OUTER_RADIUS = 41.275
RING_INNER_RADIUS = 34.925
RING_HEIGHT = 3.81
RING_CHAMFER = 3.048

plate = s3d.extrude("Plate", s3d.rect(2 * PLATE_HALF_LENGTH, 2 * PLATE_HALF_WIDTH), PLATE_THICKNESS)
outer_vertical_height = RING_HEIGHT - RING_CHAMFER
inner_top_radius = RING_INNER_RADIUS + RING_CHAMFER
outer_top_radius = RING_OUTER_RADIUS - RING_CHAMFER
ring_profile = [
    (RING_OUTER_RADIUS, 0),
    (RING_OUTER_RADIUS, outer_vertical_height),
    (outer_top_radius, RING_HEIGHT),
    (inner_top_radius, RING_HEIGHT),
    (RING_INNER_RADIUS, RING_CHAMFER),
    (RING_INNER_RADIUS, 0),
]
ring = s3d.revolve("RaisedRing", ring_profile)
ring = s3d.at(ring, z=PLATE_THICKNESS)
plate = s3d.join(plate, ring)
s3d.hole(plate, 2 * CORNER_HOLE_RADIUS, on=s3d.grid(2, 2, 2 * CORNER_HOLE_X, 2 * CORNER_HOLE_Y).move(y=0))