import sand3d as s3d

WIDTH = 80
DEPTH = 60
HEIGHT = 12
BODY_HEIGHT = 10
CORNER = 4
RECESS_WIDTH = 42
RECESS_DEPTH = 28
RECESS_DEPTH_Z = 3
RIB_WIDTH = 2
RIB_HEIGHT = 2
RIB_PITCH = 6

plate = s3d.extrude("ribbed plate", s3d.rect(WIDTH, DEPTH, r=CORNER), BODY_HEIGHT)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, DEPTH), RIB_HEIGHT), on=s3d.grid(13, 1, RIB_PITCH), z=BODY_HEIGHT)
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(RECESS_WIDTH, RECESS_DEPTH, r=1), depth=RECESS_DEPTH_Z)
s3d.hole(plate, 2, depth=BODY_HEIGHT, on=(0, 0))
