import sand3d as s3d

SIDE = 40.0
CORNER_RADIUS = 3.0
PLATE_DEPTH = 4.0
OPENING_RADIUS = 18.5
HUB_RADIUS = 8.0
SPOKE_WIDTH = 2.5
SPOKE_INNER_RADIUS = 6.0
SPOKE_OUTER_RADIUS = 20.0
HOLE_OFFSET = 16.0
HOLE_RADIUS = 1.7
SPOKE_COUNT = 8
plate = s3d.extrude("Plate", s3d.rect(SIDE, SIDE, r=CORNER_RADIUS), PLATE_DEPTH)
s3d.hole(plate, OPENING_RADIUS * 2)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(2, 2, HOLE_OFFSET * 2, HOLE_OFFSET * 2))
hub = s3d.cylinder("Hub", HUB_RADIUS * 2, PLATE_DEPTH)
spoke = s3d.box("Spoke", SPOKE_OUTER_RADIUS - SPOKE_INNER_RADIUS, SPOKE_WIDTH, PLATE_DEPTH)
spoke = s3d.at(spoke, x=(SPOKE_INNER_RADIUS + SPOKE_OUTER_RADIUS) / 2, z=0)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, 0, angle=360))
s3d.join(plate, hub, spokes)