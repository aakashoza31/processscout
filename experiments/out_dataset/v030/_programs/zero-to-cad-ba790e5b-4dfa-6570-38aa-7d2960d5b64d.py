import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
HEIGHT = 40.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 8.0
MOUNTING_HOLE_DIA = 5.0
CHAMFER = 2.0
FILLET_RADIUS = 1.0
RIB_COUNT = 8

shell = s3d.at(s3d.tube("Socket", OUTER_DIAMETER, INNER_DIAMETER, HEIGHT), z=HEIGHT / 2)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, HEIGHT)
ribs = s3d.at(rib, x=INNER_DIAMETER / 2 + RIB_THICKNESS / 2, y=-RIB_HEIGHT / 2, on=s3d.ring(RIB_COUNT, 0))
s3d.join(shell, ribs)
s3d.hole(shell, MOUNTING_HOLE_DIA, on=s3d.ring(4, OUTER_DIAMETER / 2).move(z=HEIGHT), depth=HEIGHT + 2 * RIB_HEIGHT + 2 * CHAMFER)
s3d.chamfer(shell, CHAMFER, edges="top")