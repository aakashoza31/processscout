import sand3d as s3d
import math
OUTER_RADIUS = 50.0
INNER_RADIUS = 45.0
RING_HEIGHT = 4.0
TOWER_WIDTH = 47.83
TOWER_DEPTH = 64.17
TOWER_HEIGHT = 45.0
CORNER_CHAMFER = 15.0
EDGE_FILLET = 5.0
CROSS_WIDTH = 12.0
CROSS_REACH = 46.83
TAB_WIDTH = 10.0
TAB_LENGTH = 5.8
base = s3d.tube("annular_base", OUTER_RADIUS * 2, INNER_RADIUS * 2, RING_HEIGHT)
bars = s3d.extrude("radial_bars", s3d.rect(CROSS_WIDTH, CROSS_REACH), RING_HEIGHT)
bars = s3d.at(bars, y=CROSS_REACH / 2)
bars_s = s3d.transform(s3d.copy(bars), mirror="y")
bars_e = s3d.transform(s3d.copy(bars), rz=90)
bars_w = s3d.transform(s3d.copy(bars), rz=270)
s3d.join(base, bars, bars_s, bars_e, bars_w)
pad = s3d.box("outer_pad", TAB_WIDTH, TAB_LENGTH, TAB_LENGTH)
pad = s3d.at(pad, y=OUTER_RADIUS - TAB_LENGTH / 2)
pads = [pad, s3d.transform(s3d.copy(pad), mirror="y"), s3d.transform(s3d.copy(pad), rz=90), s3d.transform(s3d.copy(pad), rz=270)]
s3d.join(base, pads)
tower = s3d.box("central_housing", TOWER_WIDTH, TOWER_DEPTH, TOWER_HEIGHT)
s3d.chamfer(tower, CORNER_CHAMFER, edges="all")
s3d.soften(tower, EDGE_FILLET, angle=35)
s3d.join(base, tower)