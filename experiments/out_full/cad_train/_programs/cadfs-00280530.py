import sand3d as s3d

WIDTH = 25.4
BASE_THICKNESS = 6.35
WALL_THICKNESS = 6.35
DEPTH = 38.1
WALL_RADIUS = WIDTH / 2
WALL_HEIGHT = WIDTH

base = s3d.at(s3d.box("Base", WIDTH, BASE_THICKNESS, DEPTH), y=-WIDTH / 2 + BASE_THICKNESS / 2)
wall_profile = s3d.poly([(-WIDTH / 2, -WIDTH / 2), (WIDTH / 2, -WIDTH / 2), (WIDTH / 2, 0), s3d.arc(center=(0, 0), r=WALL_RADIUS, start=0, end=180)])
wall = s3d.extrude("Wall", wall_profile, WALL_THICKNESS)
wall = s3d.at(wall, y=0, z=DEPTH - WALL_THICKNESS)
s3d.join(base, wall)