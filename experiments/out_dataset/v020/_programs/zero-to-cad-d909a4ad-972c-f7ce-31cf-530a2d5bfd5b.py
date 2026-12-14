import sand3d as s3d

DOME_RADIUS = 35.0
BASE_THICKNESS = 5.0
FIN_WIDTH = 5.0
FIN_HEIGHT = 18.0
FIN_DEPTH = 8.0
FIN_FILLET = 1.0
NUM_FINS = 12
HOLE_DIAMETER = 4.0
PLATE_THICKNESS = 2.0

hub = s3d.at(s3d.cone("hub", 2 * DOME_RADIUS, DOME_RADIUS, d2=0), z=BASE_THICKNESS + 4)
fin = s3d.at(s3d.extrude("fin", s3d.rect(FIN_DEPTH, FIN_WIDTH, r=FIN_FILLET), FIN_HEIGHT), z=0)
fins = s3d.at(fin, on=s3d.ring(NUM_FINS, DOME_RADIUS - FIN_DEPTH / 2 + FIN_DEPTH / 2))
s3d.join(hub, fins)
plate = s3d.at(s3d.cylinder("plate", DOME_RADIUS * 1.5, PLATE_THICKNESS), z=BASE_THICKNESS + DOME_RADIUS + 3)
s3d.join(hub, plate)
s3d.hole(hub, HOLE_DIAMETER, on=s3d.ring(6, DOME_RADIUS * 0.6).move(z=BASE_THICKNESS + DOME_RADIUS + 3))