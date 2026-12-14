import sand3d as s3d

LENGTH = 113.0
WIDTH = 20.0
PLATE_THICKNESS = 3.0
END_CHAMFER = 5.0
RAIL_INNER_Y = 8.4
WALL_HEIGHT = 12.0
HOLE_RADIUS = 1.5
COUNTERBORE_RADIUS = 3.05
COUNTERBORE_DEPTH = 1.0

plate = s3d.extrude("Frame", s3d.poly([(-LENGTH/2, -WIDTH/2), (LENGTH/2-END_CHAMFER, -WIDTH/2), (LENGTH/2, -WIDTH/2+END_CHAMFER), (LENGTH/2, WIDTH/2-END_CHAMFER), (LENGTH/2-END_CHAMFER, WIDTH/2), (-LENGTH/2, WIDTH/2)]), PLATE_THICKNESS)
for a, b in [(-46.45, -13.7), (-8.3, 35.3), (47.75, 54.9)]:
    tool = s3d.at(s3d.box("slot", b-a, 2*RAIL_INNER_Y, PLATE_THICKNESS+0.02), x=(a+b)/2, z=-0.01)
    plate = s3d.cut(plate, tool)
for x in [-51.1, 43.1]:
    plate = s3d.hole(plate, 2*HOLE_RADIUS, on=(x, 0))
    plate = s3d.hole(plate, 2*COUNTERBORE_RADIUS, depth=COUNTERBORE_DEPTH, on=s3d.Frame((x,0,PLATE_THICKNESS)).turn(rx=180))
for a, b in [(-11.5, -9.0), (35.5, 38.5)]:
    wall = s3d.at(s3d.box("partition", b-a, WIDTH, WALL_HEIGHT), x=(a+b)/2, z=PLATE_THICKNESS)
    plate = s3d.join(plate, wall)
