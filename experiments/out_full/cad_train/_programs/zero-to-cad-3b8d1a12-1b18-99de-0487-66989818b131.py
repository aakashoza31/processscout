import sand3d as s3d

LENGTH = 80.0
WIDTH = 50.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = HEIGHT - 2 * WALL_THICKNESS - 5.0
HOLE_DIAMETER = 3.0
FRONT_FILLET_RADIUS = 3.0
EDGE_CHAMFER = 0.5

body = s3d.extrude("Enclosure", s3d.rect(LENGTH, WIDTH), HEIGHT)
inner = s3d.at(s3d.extrude("Shell opening", s3d.rect(LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS), HEIGHT + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(body, inner)
ribs = s3d.at(s3d.box("End rib", WALL_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), x=LENGTH / 2 - WALL_THICKNESS / 2, z=(HEIGHT - RIB_HEIGHT) / 2)
rib_pair = [ribs, s3d.transform(s3d.copy(ribs), mirror="x")]
s3d.join(body, rib_pair)
s3d.fillet(body, FRONT_FILLET_RADIUS, edges="side")
front = s3d.Frame((0, WIDTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, on=front))