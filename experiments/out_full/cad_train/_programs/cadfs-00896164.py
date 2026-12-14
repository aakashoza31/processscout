import sand3d as s3d

WIDTH = 63.77
DEPTH = 63.81
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 10
WALL_THICKNESS = 1

base = s3d.box("Tray", WIDTH, DEPTH, WALL_THICKNESS)
left_wall = s3d.at(s3d.box("SideWall", WALL_THICKNESS, DEPTH, EXTRUSION_DEPTH), x=-WIDTH / 2 + WALL_THICKNESS / 2, z=WALL_THICKNESS)
back_wall = s3d.at(s3d.box("BackWall", WIDTH, WALL_THICKNESS, EXTRUSION_DEPTH), y=DEPTH / 2 - WALL_THICKNESS / 2, z=WALL_THICKNESS)
s3d.join(base, left_wall, back_wall)