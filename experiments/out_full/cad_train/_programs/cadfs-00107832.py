import sand3d as s3d

LENGTH = 207
WIDTH = 38.1
BASE_THICKNESS = 2.32
WALL_HEIGHT = 10
WALL_THICKNESS = 2
END_LENGTH = 50

base = s3d.box("base", LENGTH, WIDTH, BASE_THICKNESS)
left_long_wall = s3d.at(s3d.box("left rail", END_LENGTH, WALL_THICKNESS, WALL_HEIGHT), x=-(LENGTH-END_LENGTH)/2, y=WIDTH/2-WALL_THICKNESS/2, z=BASE_THICKNESS)
left_long_wall2 = s3d.at(s3d.box("left rail other", END_LENGTH, WALL_THICKNESS, WALL_HEIGHT), x=-(LENGTH-END_LENGTH)/2, y=-WIDTH/2+WALL_THICKNESS/2, z=BASE_THICKNESS)
right_long_wall = s3d.at(s3d.box("right rail", END_LENGTH, WALL_THICKNESS, WALL_HEIGHT), x=(LENGTH-END_LENGTH)/2, y=WIDTH/2-WALL_THICKNESS/2, z=BASE_THICKNESS)
right_long_wall2 = s3d.at(s3d.box("right rail other", END_LENGTH, WALL_THICKNESS, WALL_HEIGHT), x=(LENGTH-END_LENGTH)/2, y=-WIDTH/2+WALL_THICKNESS/2, z=BASE_THICKNESS)
end_walls = s3d.at(s3d.box("end wall", WALL_THICKNESS, WIDTH, WALL_HEIGHT), x=-LENGTH/2+WALL_THICKNESS/2, z=BASE_THICKNESS)
end_wall2 = s3d.at(s3d.box("end wall far", WALL_THICKNESS, WIDTH, WALL_HEIGHT), x=LENGTH/2-WALL_THICKNESS/2, z=BASE_THICKNESS)
s3d.join(base, left_long_wall, left_long_wall2, right_long_wall, right_long_wall2, end_walls, end_wall2)