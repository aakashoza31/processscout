import sand3d as s3d

LENGTH = 1950.0
WIDTH = 1050.0
FLOOR_THICKNESS = 35.0
END_WALL_THICKNESS = 35.0
END_WALL_HEIGHT = 600.0
SIDE_WALL_THICKNESS = 35.0
SIDE_WALL_HEIGHT = 200.0

floor = s3d.box("floor", LENGTH, WIDTH, FLOOR_THICKNESS)
end_wall = s3d.at(s3d.box("end_wall", END_WALL_THICKNESS, WIDTH, END_WALL_HEIGHT), x=LENGTH / 2 - END_WALL_THICKNESS / 2, z=FLOOR_THICKNESS)
end_wall_other = s3d.transform(s3d.copy(end_wall), mirror="x")
side_wall = s3d.at(s3d.box("side_wall", LENGTH, SIDE_WALL_THICKNESS, SIDE_WALL_HEIGHT), y=WIDTH / 2 - SIDE_WALL_THICKNESS / 2, z=FLOOR_THICKNESS)
side_wall_other = s3d.transform(s3d.copy(side_wall), mirror="y")
s3d.join(floor, end_wall, end_wall_other, side_wall, side_wall_other)