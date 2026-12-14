import sand3d as s3d

WIDTH = 80.0
LENGTH = 30.0
THICKNESS = 5.0
FILLET_RADIUS = 2.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
RIB_COUNT = 2
RIB_DEPTH = 3.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 20.0

part = s3d.at(s3d.box("part", WIDTH, LENGTH, THICKNESS), z=RIB_HEIGHT / 2 - THICKNESS / 2)
s3d.fillet(part, FILLET_RADIUS, edges="side")
rib = s3d.box("rib", RIB_DEPTH, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(s3d.copy(rib), x=-WIDTH / 2 + RIB_DEPTH / 2, y=-RIB_SPACING / 2)
ribs = s3d.join(ribs, s3d.at(rib, x=-WIDTH / 2 + RIB_DEPTH / 2, y=RIB_SPACING / 2))
s3d.join(part, ribs)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, LENGTH / 2, RIB_HEIGHT / 2), normal=(0, 1, 0)).move(x=HOLE_OFFSET), depth=WIDTH + LENGTH)