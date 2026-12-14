import sand3d as s3d

LENGTH = 70
WIDTH = 30
THICKNESS = 8
HOLE_D = 4.5
HOLE_PITCH = 44
CENTER_HOLE_D = 5
CENTER_RECESS_D = 9
CENTER_RECESS_DEPTH = 2
RIB_WIDTH = 3
RIB_LENGTH = 22
RIB_HEIGHT = 4
RIB_SPACING = 11

plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH, chamfer=2), THICKNESS)
s3d.chamfer(plate, 1.5, edges="top bottom")
s3d.hole(plate, HOLE_D, on=s3d.grid(2, 1, HOLE_PITCH, 0))
s3d.hole(plate, CENTER_HOLE_D)
s3d.pocket(plate, s3d.circle(CENTER_RECESS_D), depth=CENTER_RECESS_DEPTH)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(3, 1, RIB_SPACING), z=THICKNESS)
s3d.join(plate, ribs)
