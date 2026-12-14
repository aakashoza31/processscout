import sand3d as s3d

CORE_RADIUS = 30
CORE_HEIGHT = 40
LIP_THICKNESS = 5
LIP_HEIGHT = 8
CHAMFER_DIST = 1
HOLE_DIAMETER = 4
HOLE_OFFSET = 20
NOTCH_WIDTH = 10
NOTCH_DEPTH = 2
RIB_WIDTH = 4

base = s3d.cylinder("result", CORE_RADIUS * 2, CORE_HEIGHT)
lip = s3d.at(s3d.cylinder("lip", (CORE_RADIUS + LIP_THICKNESS) * 2, LIP_HEIGHT), z=CORE_HEIGHT)
s3d.join(base, lip)
rib = s3d.extrude("rib", s3d.rect(LIP_THICKNESS, RIB_WIDTH, chamfer=CHAMFER_DIST), LIP_HEIGHT)
rib = s3d.at(rib, x=CORE_RADIUS, z=CORE_HEIGHT + LIP_HEIGHT)
s3d.join(base, rib)
notch = s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_DEPTH)
notch = s3d.at(notch, x=CORE_RADIUS + LIP_THICKNESS / 2, z=CORE_HEIGHT + 2 * LIP_HEIGHT - NOTCH_DEPTH)
s3d.cut(base, notch)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))