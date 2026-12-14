import sand3d as s3d

LENGTH = 8500
WIDTH = 4000
HEIGHT = 4820
WALL_THICKNESS = 110
PARTITION_POSITION = 5740
PARTITION_THICKNESS = WALL_THICKNESS
PARTITION_HEIGHT = 2300

outer = s3d.at(s3d.box("outer", LENGTH, WIDTH, HEIGHT), x=0, y=0)
inner_length = LENGTH - 2 * WALL_THICKNESS
inner_width = WIDTH - 2 * WALL_THICKNESS
inner_height = HEIGHT - WALL_THICKNESS
cavity = s3d.at(s3d.box("cavity", inner_length, inner_width, inner_height + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
partition = s3d.at(s3d.box("partition", PARTITION_THICKNESS, WIDTH, PARTITION_HEIGHT), x=PARTITION_POSITION + PARTITION_THICKNESS / 2 - LENGTH / 2)
s3d.join(outer, partition)