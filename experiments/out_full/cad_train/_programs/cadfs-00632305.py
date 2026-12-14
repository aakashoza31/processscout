import sand3d as s3d

OUTER_RADIUS = 125
INNER_RADIUS = 105
BASE_THICKNESS = 10
RIM_HEIGHT = 25
CENTER_HOLE_RADIUS = 11.1
HOLE_DIAMETER = 3.3
COUNTERBORE_DIAMETER = 6.5
COUNTERBORE_DEPTH = 3.5

part = s3d.cylinder("Part", OUTER_RADIUS * 2, BASE_THICKNESS)
rim = s3d.tube("Rim", OUTER_RADIUS * 2, INNER_RADIUS * 2, RIM_HEIGHT)
rim = s3d.at(rim, z=BASE_THICKNESS)
s3d.join(part, rim)
s3d.hole(part, CENTER_HOLE_RADIUS * 2)
mounts = s3d.grid(2, 2, 31, 31).move(x=-15.5, y=-15.5)
s3d.hole(part, HOLE_DIAMETER, on=mounts, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
mounts = s3d.grid(2, 2, 100, 100).move(x=-50, y=-50)
s3d.hole(part, HOLE_DIAMETER, on=mounts, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
rim_mounts = s3d.grid(2, 2, 46, 21).move(x=-23, y=79.5)
s3d.hole(part, HOLE_DIAMETER, on=rim_mounts, cbore=(COUNTERBORE_DIAMETER, 3))
s3d.chamfer(part, 5, angle=30)