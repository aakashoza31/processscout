import sand3d as s3d
OUTER_RADIUS = 40
FLANGE_HEIGHT = 12
WALL_THICKNESS = 2
RIB_COUNT = 12
RIB_HEIGHT = 4
RIB_WIDTH = 2
RIB_OVERLAP = 0.5
BLIND_HOLE_DIAMETER = 10
BLIND_HOLE_DEPTH = 8
INNER_FILLET_RADIUS = 0.6
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CAVITY_HEIGHT = FLANGE_HEIGHT - 2 * WALL_THICKNESS
shell = s3d.cylinder("flanged shell", 2 * OUTER_RADIUS, FLANGE_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", 2 * INNER_RADIUS, CAVITY_HEIGHT), z=WALL_THICKNESS)
s3d.cut(shell, cavity)
rib = s3d.box("radial rib", RIB_HEIGHT, RIB_WIDTH, FLANGE_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_RADIUS - RIB_OVERLAP + RIB_HEIGHT / 2))
s3d.join(shell, ribs)
s3d.hole(shell, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=shell.face("bottom"))
s3d.fillet(shell, INNER_FILLET_RADIUS, edges="side")